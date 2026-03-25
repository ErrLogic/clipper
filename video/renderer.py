import subprocess
import os

def render_clips(input_path, segments, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    print("[D] Rendering clips...")

    for seg in segments:
        out_path = f"{output_dir}/clip_{seg['id']:03d}.mp4"
        duration = seg["end"] - seg["start"]

        cmd = [
            "ffmpeg",
            "-y",
            "-loglevel", "error",
            "-i", input_path,
            "-ss", str(seg["start"]),
            "-t", str(duration),
            "-vf", "crop=ih*9/16:ih",
            "-c:v", "libx264",
            "-preset", "veryfast",
            "-crf", "23",
            "-c:a", "aac",
            "-movflags", "+faststart",
            out_path
        ]

        subprocess.run(cmd, check=True)

    print(f"[D] Done → {len(segments)} clips")