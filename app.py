from flask import Flask, request, render_template, Response
import yt_dlp
import sys
import os
import time
from pathlib import Path
from threading import Thread
from queue import Queue

def resource_path(relative_path):
    """Fonction qui retourne le bon chemin selon si l'appli est packagée ou non"""
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

app = Flask(__name__, template_folder=resource_path("templates"), static_folder=resource_path("static"))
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
        progress_queue.put(f"{uid}:error")

@app.route("/progress")
def progress():
    def event_stream():
        while True:
            uid = progress_queue.get()
            print(f"[PROGRESS SENT] {uid}")
            yield f"data: {uid}\n\n"
    return Response(event_stream(), mimetype='text/event-stream')

import uuid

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
