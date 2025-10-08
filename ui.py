import gradio as gr
import requests

def download_video(url, format_choice):
    try:
        response = requests.post("http://localhost:8000/download", json={"url": url, "format": format_choice})
        if response.status_code == 200:
            data = response.json()
            return f"Download completed! File: {data['filename']}"
        else:
            return f"Error: {response.text}"
    except Exception as e:
        return f"Error: {str(e)}"

# Gradio Interface
with gr.Blocks() as demo:
    gr.Markdown("# Video Downloader")
    gr.Markdown("Enter a video URL to download using yt-dlp.")

    with gr.Row():
        url_input = gr.Textbox(label="Video URL", placeholder="https://www.youtube.com/watch?v=...")
        format_dropdown = gr.Dropdown(
            choices=["best[ext=mp4]", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best"],
            value="best[ext=mp4]",
            label="Format"
        )

    download_btn = gr.Button("Download")
    output = gr.Textbox(label="Result", interactive=False)

    download_btn.click(fn=download_video, inputs=[url_input, format_dropdown], outputs=output)

if __name__ == "__main__":
    demo.launch()