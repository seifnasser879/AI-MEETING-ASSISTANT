import subprocess
import os
from transformers import pipeline
import torch
from config import audio_path , device , text_path , model_path
import subprocess
import os
from transformers import pipeline

def preprocess_video(url, output_folder, device):
    os.makedirs(output_folder, exist_ok=True)

    command = [
        "yt-dlp",
        "-f", "bestaudio/best",
        "--extract-audio",
        "--audio-format", "mp3",
        "-o", f"{output_folder}/%(title)s.%(ext)s",
        url
    ]

    subprocess.run(command)

    mp3_path = None
    for file in os.listdir(output_folder):
        if file.endswith(".mp3"):
            mp3_path = os.path.join(output_folder, file)
            break

    if not mp3_path:
        raise Exception("MP3 file not found!")

    asr_pipeline = pipeline(
        "automatic-speech-recognition",
        model=model_path,
        chunk_length_s=30,
        device=device,
    )
    print ("transcriping")
    result = asr_pipeline(mp3_path)
    print ("done")

    text= result["text"]
    file_name = os.path.splitext(os.path.basename(mp3_path))[0]
    
    return text , file_name
print("done ")