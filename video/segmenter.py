def is_sentence_end(word: str):
    return word.endswith((".", "!", "?"))

def is_pause(prev_word, curr_word, threshold=0.6):
    return (curr_word["start"] - prev_word["end"]) >= threshold


def generate_segments(words, window=20, overlap=5, min_words=8):
    segments = []

    t = 0
    end_time = words[-1]["end"]
    step = window - overlap
    seg_id = 1

    while t < end_time:
        candidate = [
            w for w in words
            if t <= w["start"] <= t + window
        ]

        if len(candidate) < min_words:
            t += step
            continue

        cut_idx = None

        for i in range(len(candidate) - 1):
            w = candidate[i]
            nxt = candidate[i + 1]

            if is_sentence_end(w["word"]):
                cut_idx = i
            elif is_pause(w, nxt):
                cut_idx = i

        if cut_idx is None:
            cut_idx = len(candidate) - 1

        seg_words = candidate[: cut_idx + 1]

        segments.append({
            "id": seg_id,
            "start": round(seg_words[0]["start"], 2),
            "end": round(seg_words[-1]["end"], 2),
            "text": " ".join(w["word"] for w in seg_words)
        })

        seg_id += 1
        t = max(seg_words[-1]["end"] - overlap, t + step)

    return segments