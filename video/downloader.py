import subprocess
import os
import sys
from config import RAW_VIDEO_PATH

def download_video(youtube_url: str):
    os.makedirs("data/raw", exist_ok=True)

    """
    Download YouTube video to local file.
    Detect expired / invalid cookies and exit gracefully.
    """
    print("[A] Downloading video...")

    cmd = [
        "yt-dlp",
        "--js-runtimes", "node",
        "--remote-components", "ejs:github",
        "--cookies", "cookies.txt",
        "--user-agent", "Mozilla/5.0",
        "--no-check-certificate",
        "-f", "bv*[vcodec^=h264][height>=720]/bv*[height>=720]+ba[acodec^=aac]/b",
        "--merge-output-format", "mp4",
        "-o", RAW_VIDEO_PATH,
        youtube_url
    ]

    try:
        subprocess.run(
            cmd,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
    except subprocess.CalledProcessError as e:
        stderr = e.stderr.lower() if e.stderr else ""

        # === AUTH / COOKIE ERRORS ===
        if (
                "sign in to confirm" in stderr
                or "not a bot" in stderr
                or "cookies" in stderr
                or "authentication" in stderr
        ):
            print("\n[ERROR] YouTube authentication failed.")
            print("[HINT] Cookies kemungkinan EXPIRED atau INVALID.")
            print("[ACTION]")
            print(" - Re-export cookies.txt dari browser")
            print(" - Pastikan sudah login & play video YouTube")
            print(" - Jangan edit cookies.txt manual")
            print("\n[EXIT] Pipeline dihentikan.\n")
            sys.exit(2)

        # === FORMAT / JS ERRORS ===
        if "no supported javascript runtime" in stderr:
            print("\n[ERROR] JavaScript runtime tidak tersedia.")
            print("[HINT] Install Node.js dan pastikan bisa dipanggil via `node`.")
            print("\n[EXIT] Pipeline dihentikan.\n")
            sys.exit(3)

        # === GENERIC ERROR ===
        print("\n[ERROR] Gagal download video.")
        print("[STDERR]")
        print(e.stderr)
        print("\n[EXIT] Pipeline dihentikan.\n")
        sys.exit(1)

    if not os.path.exists(RAW_VIDEO_PATH):
        print("\n[ERROR] Download selesai tapi file video tidak ditemukan.")
        print("[HINT] Cek yt-dlp output di atas.")
        sys.exit(4)

    print(f"[A] Video saved to {RAW_VIDEO_PATH}")