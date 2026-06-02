from preprocessor import preprocess_video
from text_preparator import prepare_text
from agents.summerizer_agent import summarizer_agent
from agents.Extractor_agent import extractor_agent
from config import audio_path, index_path, text_path, device
import os
import shutil



def clear_folder(path):
    if os.path.exists(path):
        shutil.rmtree(path)
    os.makedirs(path, exist_ok=True)


def pipeline(url: str):

    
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


    summary_path = summarizer_agent(text, file_name)

    csv_path = extractor_agent(
        transcript=text,
        file_name=file_name
    )


    vector_store = prepare_text(path=summary_path)

    return {
        "summary": summary_path,
        "tasks": csv_path,
        "vector_db": vector_store
    }
    
print ("pipline ddone ")