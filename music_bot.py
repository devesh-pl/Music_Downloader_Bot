import subprocess
import os

# Playlist (or video + playlist) URL
URL = ""

# Output folder
OUTPUT_DIR = os.path.expanduser("~/Desktop/MusicDownloader/downloads")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# yt-dlp command arguments
command = [
    "yt-dlp",
    "--extract-audio",
    "--audio-format", "mp3",
    "--audio-quality", "320k",
    "--output", os.path.join(OUTPUT_DIR, "%(title)s.%(ext)s"),
    "--cookies-from-browser", "chrome",
    "--ignore-errors",
    "--no-overwrites",
    "--playlist-start", "1",
    URL
]

# Run downloading
try:
    subprocess.run(command)
    print("\n✅ Download completed or reached the end!")
except KeyboardInterrupt:
    print("\n⛔ Download interrupted by user.")


