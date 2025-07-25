from flask import Flask, send_file, request, session, jsonify, render_template, Response
import yt_dlp
import sys
import os
import io
import time
from pathlib import Path
from threading import Thread, Lock
from queue import Queue

failed_urls_storage = []
failed_urls_lock = Lock()

def resource_path(relative_path):
    """Fonction qui retourne le bon chemin selon si l'appli est packagée ou non"""
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

app = Flask(__name__, template_folder=resource_path("templates"), static_folder=resource_path("static"))
app.secret_key = "L1fc1e.L2c'eq'olfe!"
progress_queue = Queue()

def get_download_folder():
    return str(Path.home() / "Downloads")

def get_ffmpeg_path():
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.abspath('.')
    
    return os.path.join(base_path, 'bin')

def convert_yt_mp3(url, uid):
    destination = get_download_folder()
    ffmpeg_path = get_ffmpeg_path()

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

        print(f"[SUCCESS] Download completed for {url}")
        progress_queue.put(f"{uid}:success")

    except Exception as e:
        print(f"[ERROR] Download failed for {url}: {e}")
        progress_queue.put(f"{uid}:error:{url}")

@app.route('/register-failed-urls', methods=['POST'])
def register_failed_urls():
    urls = request.get_json().get('urls', [])
    print("[DEBUG] Reçues depuis JS :", urls)
    with failed_urls_lock:
        failed_urls_storage.clear()
        failed_urls_storage.extend(urls)
    return jsonify({"status": "ok"})

@app.route("/download-error-file")
def download_error_file():
    with failed_urls_lock:
        urls = list(failed_urls_storage)
    print("[DEBUG] Contenu de session['failed_urls'] :", urls)
    
    content = '\n'.join(urls)

    return send_file(
        io.BytesIO(content.encode('utf-8')),
        mimetype='text/plain',
        as_attachment=True,
        download_name='failed_downloads.txt'
    )

@app.route("/progress")
def progress():
    def event_stream():
        while True:
            uid = progress_queue.get()
            print(f"[PROGRESS SENT] {uid}")
            yield f"data: {uid}\n\n"
    return Response(event_stream(), mimetype='text/event-stream')

@app.route("/", methods=["GET", "POST"])
def index():
    results = None

    if request.method == "POST":
        urls = request.form.getlist("url")
        uids = request.form.getlist("uids")

        for url, uid in zip(urls, uids):
            url = url.strip()
            if url.startswith("https://www.youtube.com/watch") and url:
                Thread(target=convert_yt_mp3, args=(url, uid)).start()

        return render_template("index.html", results=results)
    
    return render_template("index.html")
