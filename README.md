# 🎵 MusicDownloader Bot

A simple Python script to download audio (MP3) or video from YouTube playlists or individual links using **yt-dlp**.  

## 🚀 Features
- Download entire YouTube playlists in **MP3** format.  
- Resume downloading from a specific song number (e.g., start at track 80).  
- Uses your browser’s **cookies** for login-protected playlists.  
- Cross-platform: Works on **macOS**, **Linux**, and **Windows**.  

---

## 📦 Requirements
- Python 3.7+  
- `yt-dlp`  
- `ffmpeg`  

Install requirements:
```bash
pip install yt-dlp
brew install ffmpeg   # macOS (with Homebrew)

🔑 Cookies Setup

Some playlists may require login (e.g., private or age-restricted).
This script uses cookies from your browser automatically.

Option 1 – Use cookies from Chrome/Brave/Edge:
yt-dlp --cookies-from-browser chrome "YOUTUBE_LINK"


The script internally supports this, so you don’t have to export cookies manually.

▶️ Usage

Run the bot:

python3 music_bot.py


You’ll be asked:

Enter the YouTube playlist URL.

Choose whether to download from the beginning or start from a specific song.

The bot will download MP3s into the downloads/ folder.

