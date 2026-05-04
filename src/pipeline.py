from preprocessor import preprocess_video
from text_preparator import prepare_text
from agents.summerizer_agent import summarizer_agent
from agents.Extractor_agent import extractor_agent
from config import audio_path, index_path, text_path, device
import os
import shutil


# ----------------------------
# Clean old data
# ----------------------------
def clear_folder(path):
    if os.path.exists(path):
        shutil.rmtree(path)
    os.makedirs(path, exist_ok=True)


def pipeline(url: str):

    # 🔥 STEP 0: RESET ALL OLD DATA
    clear_folder(audio_path)
    clear_folder(text_path)
    clear_folder(index_path)

    # ----------------------------
    # STEP 1: Transcribe video
    # ----------------------------
    text, file_name = preprocess_video(
        url=url,
        output_folder=audio_path,
        device=device
    )

    # ----------------------------
    # STEP 2: Summarizer → .txt
    # ----------------------------
    summary_path = summarizer_agent(text, file_name)

    # ----------------------------
    # STEP 3: Extract tasks → CSV
    # ----------------------------
    csv_path = extractor_agent(
        transcript=text,
        file_name=file_name
    )

    # ----------------------------
    # STEP 4: RAG on summary ONLY
    # ----------------------------
    vector_store = prepare_text(path=summary_path)

    return {
        "summary": summary_path,
        "tasks": csv_path,
        "vector_db": vector_store
    }
    
print ("pipline ddone ")