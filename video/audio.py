import subprocess
import os
from config import RAW_VIDEO_PATH, AUDIO_PATH

def extract_audio(video_path=RAW_VIDEO_PATH, audio_path=AUDIO_PATH):
    os.makedirs("data/audio", exist_ok=True)

    cmd = [
        "ffmpeg",
        "-y",
        "-loglevel", "error",
        "-i", video_path,
        "-ac", "1",
        "-ar", "16000",
        audio_path
    ]

    print("[B] Extracting audio...")
    subprocess.run(cmd, check=True)
    print(f"[B] Saved → {audio_path}")