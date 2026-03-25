from faster_whisper import WhisperModel
from config import WHISPER_MODEL

def transcribe_audio(audio_path: str):
    print("[C] Transcribing...")

    model = WhisperModel(
        WHISPER_MODEL,
        device="cpu",
        compute_type="int8"
    )

    segments, _ = model.transcribe(
        audio_path,
        word_timestamps=True,
        vad_filter=True
    )

    words = []

    for segment in segments:
        if segment.words is None:
            continue

        for w in segment.words:
            if not w.word.strip():
                continue

            words.append({
                "start": round(w.start, 3),
                "end": round(w.end, 3),
                "word": w.word.strip()
            })

    print(f"[C] Total words: {len(words)}")
    return words