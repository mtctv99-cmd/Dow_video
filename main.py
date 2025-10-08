from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import yt_dlp
import os
from datetime import datetime

app = FastAPI(title="Video Downloader API", description="API to download videos using yt-dlp")

class DownloadRequest(BaseModel):
    url: str
    format: str = "best[ext=mp4]"

DOWNLOAD_PATH = os.environ.get('DOWNLOAD_PATH', 'downloads')

if not os.path.exists(DOWNLOAD_PATH):
    os.makedirs(DOWNLOAD_PATH)

@app.post("/download")
async def download_video(request: DownloadRequest):
    try:
        ydl_opts = {
            'format': request.format,
            'outtmpl': os.path.join(DOWNLOAD_PATH, '%(title)s.%(ext)s'),
            'quiet': False,
            'no_warnings': True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(request.url, download=True)
            filename = ydl.prepare_filename(info)
            return {"message": "Download completed", "filename": filename, "timestamp": datetime.now().isoformat()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "Video Downloader API is running"}