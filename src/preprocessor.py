import subprocess
import os
from transformers import pipeline
import torch
from config import audio_path , device , text_path , model_path
import subprocess
import os
from transformers import pipeline



def extract_text_from_subtitle(subtitle_path):
    text = []
    
    with open(subtitle_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    for line in lines:
        line = line.strip()
        if line and '-->' not in line and not line.startswith('WEBVTT') and not line[0].isdigit():
            text.append(line)
    
    return ' '.join(text)

def preprocess_video(url, output_folder, device):
    os.makedirs(output_folder, exist_ok=True)

    # First, try to extract English subtitles only
    print("Attempting to extract English subtitles...")
    subtitle_command = [
        "yt-dlp",
        "--write-subs",
        "--write-auto-subs",
        "--sub-langs", "en.*",
        "--skip-download",
        "-o", f"{output_folder}/%(title)s",
        url
    ]
    subprocess.run(subtitle_command, capture_output=True)

    # Check for subtitle files
    subtitle_path = None
    file_name = None
    
    for file in os.listdir(output_folder):
        if file.endswith((".vtt", ".srt")):
            subtitle_path = os.path.join(output_folder, file)
            file_name = os.path.splitext(file)[0]
            print(f"Subtitles found! Extracting text from {file}...")
            text = extract_text_from_subtitle(subtitle_path)
            return text, file_name

    print("No subtitles found. Downloading audio for ASR...")
    command = [
        "yt-dlp",
        "-f", "bestaudio/best",
        "--extract-audio",
        "--audio-format", "mp3",
        "-o", f"{output_folder}/%(title)s.%(ext)s",
        url
    ]
    subprocess.run(command, capture_output=True)

    mp3_path = None
    for file in os.listdir(output_folder):
        if file.endswith(".mp3"):
            mp3_path = os.path.join(output_folder, file)
            break

    if not mp3_path:
        raise Exception("MP3 file not found!")

    file_name = os.path.splitext(os.path.basename(mp3_path))[0]

    print("Running ASR pipeline...")
    asr_pipeline = pipeline(
        "automatic-speech-recognition",
        model=model_path,
        chunk_length_s=30,
        device=device,
    )
    result = asr_pipeline(mp3_path)
    print("Transcription complete")

    text = result["text"]
    
    return text, file_name