import os

from video.downloader import download_video
from video.audio import extract_audio
from video.transcriber import transcribe_audio
from video.segmenter import generate_segments
from video.renderer import render_clips

from config import RAW_VIDEO_PATH, AUDIO_PATH, CLIP_DIR


def ensure_dirs():
    os.makedirs("data/raw", exist_ok=True)
    os.makedirs("data/audio", exist_ok=True)
    os.makedirs(CLIP_DIR, exist_ok=True)


def main():
    url = input("YouTube URL: ")

    ensure_dirs()

    # 1. Download
    download_video(url)

    # 2. Extract audio
    extract_audio(RAW_VIDEO_PATH, AUDIO_PATH)

    # 3. Transcribe
    words = transcribe_audio(AUDIO_PATH)

    # 4. Generate segments (AUTO)
    segments = generate_segments(words)

    print(f"[INFO] Segments generated: {len(segments)}")

    # 5. Render clips
    render_clips(
        input_path=RAW_VIDEO_PATH,
        segments=segments,
        output_dir=CLIP_DIR
    )

    print("[DONE] Full pipeline complete")


if __name__ == "__main__":
    main()