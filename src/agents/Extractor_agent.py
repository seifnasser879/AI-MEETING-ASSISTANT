from crewai import Agent, Task, Crew
import os
import json
import pandas as pd
import time
import re
from config import text_path, llm



def split_text(text, max_chars=2500, overlap=200):
    chunks = []
    start = 0

    while start < len(text):
        end = start + max_chars
        chunks.append(text[start:end])
        start = end - overlap

    return chunks


def safe_kickoff(crew, max_retries=5):
    for attempt in range(max_retries):
        try:
            return crew.kickoff()

        except Exception as e:
            error_msg = str(e)

            if "rate_limit" in error_msg or "429" in error_msg:
                match = re.search(r"try again in (\d+\.?\d*)s", error_msg)

                if match:
                    wait_time = float(match.group(1)) + 1
                else:
                    wait_time = 5 + attempt * 2

                print(f"⏳ Rate limited... waiting {wait_time}s")
                time.sleep(wait_time)
            else:
                raise e

    raise Exception("Max retries exceeded")



def safe_json_load(text):
    try:
        return json.loads(text)
    except:
        # try to extract JSON part only
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(0))
            except:
                return {"tasks": []}
        return {"tasks": []}



def extractor_agent(transcript, file_name):

    os.makedirs(text_path, exist_ok=True)

    # STEP 1: SPLIT
    chunks = split_text(transcript)

    partial_results = []

    # STEP 2: PROCESS CHUNKS
    for chunk in chunks:

        extractor = Agent(
            role="Task Extractor",
            goal="Extract actionable tasks from meeting chunks",
            backstory="Expert in identifying tasks, ownership, and deadlines.",
            llm=llm,
            verbose=False
        )

        task = Task(
            description=f"""
Extract ALL actionable tasks:

{chunk}

Rules:
- Only clear tasks
- No vague ideas
- Fields:
  task_description, owner, deadline, status, context
- owner = 'Unassigned' if missing
- deadline = YYYY-MM-DD or 'TBD'
- status = pending (default)
- Output STRICT JSON

Format:
{{
  "tasks": [...]
}}
""",
            expected_output="Valid JSON",
            agent=extractor
        )

        crew = Crew(
            agents=[extractor],
            tasks=[task],
            verbose=False
        )

        # ✅ SAFE CALL
        result = safe_kickoff(crew)

        raw_output = result.raw if hasattr(result, "raw") else str(result)

        data = safe_json_load(raw_output)
        partial_results.extend(data.get("tasks", []))


        time.sleep(2)

    final_agent = Agent(
        role="Task Consolidator",
        goal="Merge and deduplicate tasks",
        backstory="Combines multiple task lists into one clean output.",
        llm=llm,
        verbose=False
    )

    final_task = Task(
        description=f"""
Clean and merge these tasks:

{partial_results}

Rules:
- Remove duplicates
- Keep valid tasks only
- Do NOT hallucinate
- Output STRICT JSON

Format:
{{
  "tasks": [...]
}}
""",
        expected_output="Final JSON",
        agent=final_agent
    )

    final_crew = Crew(
        agents=[final_agent],
        tasks=[final_task],
        verbose=False
    )

    final_result = safe_kickoff(final_crew)

    final_raw = final_result.raw if hasattr(final_result, "raw") else str(final_result)

    final_data = safe_json_load(final_raw)

    tasks = final_data.get("tasks", [])

    # STEP 4: SAVE CSV
    df = pd.DataFrame(tasks)

    csv_path = os.path.join(text_path, f"{file_name}.csv")
    df.to_csv(csv_path, index=False)

    return csv_path