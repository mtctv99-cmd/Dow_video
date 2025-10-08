# Video Downloader Tool

Công cụ download video sử dụng yt-dlp với FastAPI và Gradio.

## Cài đặt

1. Cài đặt dependencies:
   ```
   pip install -r requirements.txt
   ```

## Cấu hình (tùy chọn)

- Để thay đổi đường dẫn lưu file tải về, set biến môi trường `DOWNLOAD_PATH`:
  ```
  set DOWNLOAD_PATH=C:\path\to\your\download\folder
  ```
  Hoặc chỉnh sửa trong `run.bat`.

## Chạy ứng dụng

### Cách 1: Sử dụng file run.bat (khuyến nghị)
```
run.bat
```

### Cách 2: Chạy thủ công
1. Chạy FastAPI backend:
   ```
   uvicorn main:app --reload
   ```

2. Chạy Gradio UI (trong terminal khác):
   ```
   python ui.py
   ```

## Sử dụng

- Mở Gradio UI trong browser (thường là http://127.0.0.1:7860)
- Nhập URL video
- Chọn format (tùy chọn)
- Click "Download"
- Video sẽ được download vào thư mục `downloads`