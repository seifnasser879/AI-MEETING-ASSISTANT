from crewai import Agent, Task, Crew
import os
import time
import re
from config import text_path, llm


# ---------------------------
# 1. TEXT SPLITTER
# ---------------------------
def split_text(text, max_chars=4000, overlap=300):  # slightly smaller chunks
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
                # extract "try again in Xs"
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



def summarizer_agent(transcript, file_name):

    os.makedirs(text_path, exist_ok=True)

    # STEP 1: SPLIT TRANSCRIPT
    chunks = split_text(transcript)

    partial_summaries = []

    # STEP 2: PROCESS EACH CHUNK
    for chunk in chunks:

        summarizer = Agent(
            role="Meeting Summarizer",
            goal="Extract detailed, information-rich structured notes from meeting chunks without losing information",
            backstory="You extract key facts, decisions, and actions from meeting text.",
            llm=llm,
            verbose=False
        )

        task = Task(
            description=f"""
You are NOT summarizing briefly.
You are extracting FULL detailed notes from this meeting chunk.

{chunk}

Return a VERY DETAILED structured output:

- Topics discussed (with explanations)
- All decisions (with context)
- All action items (who, what, why)
- Important statements (keep useful wording)
- Numbers, metrics, timelines
- Open questions / unresolved points

IMPORTANT:
- Do NOT shorten aggressively
- Do NOT skip details
- Preserve as much information as possible
""",
            expected_output="Short structured summary",
            agent=summarizer
        )

        crew = Crew(
            agents=[summarizer],
            tasks=[task],
            verbose=False
        )

        # ✅ USE SAFE KICKOFF
        result = safe_kickoff(crew)

        partial_summaries.append(
            result.raw if hasattr(result, "raw") else str(result)
        )

        
        time.sleep(2)

    # STEP 3: MERGE RESULTS
    final_agent = Agent(
        role="Senior Meeting Synthesizer",
        goal="Combine partial summaries into one final report",
        backstory="You create clean structured meeting summaries from fragments.",
        llm=llm,
        verbose=False
    )

    final_task = Task(
        description=f"""
You are creating a COMPLETE meeting report from detailed notes.

{partial_summaries}

Generate a COMPREHENSIVE report:

- Executive Summary (rich, not short)
- Detailed Discussion (sectioned by topic)
- Decisions (with reasoning)
- Action Items (owner + deadline if available)
- Risks / Issues
- Key Metrics & Numbers
- Key Participants (with contributions)

IMPORTANT:
- Expand, do NOT compress
- Merge duplicates but keep all information
- Write like a professional meeting report
""",
        expected_output="Final structured summary",
        agent=final_agent
    )

    final_crew = Crew(
        agents=[final_agent],
        tasks=[final_task],
        verbose=False
    )

    
    final_result = safe_kickoff(final_crew)

    output_text = (
        final_result.raw if hasattr(final_result, "raw") else str(final_result)
    )

    # STEP 4: SAVE FILE
    path = os.path.join(text_path, f"{file_name}.txt")

    with open(path, "w", encoding="utf-8") as f:
        f.write(output_text)

    return path