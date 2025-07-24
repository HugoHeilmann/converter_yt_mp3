from flask import Flask, request, render_template
import yt_dlp
import os
from pathlib import Path

app = Flask(__name__)

def get_download_folder():
    return str(Path.home() / "Downloads")

def convert_yt_mp3(url):
    destination = get_download_folder()
    ffmpeg_path = os.path.join(os.getcwd(), "bin")

    try:
        options = {
            'format': 'bestaudio/best',
            'outtmpl': os.path.join(destination, '%(title)s.%(ext)s'),
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'ffmpeg_location': ffmpeg_path,
        }
        with yt_dlp.YoutubeDL(options) as ydl:
            ydl.download([url])
        return "✅ Téléchargement et conversion terminés."
    except Exception as e:
        return f"❌ Erreur : {e}"

@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    if request.method == "POST":
        urls = request.form.getlist("url")
        results = []

        for url in urls:
            url = url.strip()
            if url.startswith("https://www.youtube.com/watch") and url:
                results.append(convert_yt_mp3(url))

    return render_template("index.html", results="<br>".join(results)) if results else None

if __name__ == "__main__":
    app.run(debug=True)
