@echo off
echo Starting Video Downloader Tool...

REM Set download path (optional, defaults to 'downloads')
REM set DOWNLOAD_PATH=C:\path\to\your\download\folder

REM Start FastAPI server
start "FastAPI Server" uvicorn main:app --reload

REM Wait a bit for server to start
timeout /t 2 /nobreak > nul

REM Start Gradio UI
start "Gradio UI" python ui.py

echo Both server and UI are starting...
echo FastAPI: http://127.0.0.1:8000
echo Gradio: http://127.0.0.1:7860
pause