import threading
import webview
import os
from app import app

def start_flask():
    app.run()

if __name__ == "__main__":
    flask_thread = threading.Thread(target=start_flask)
    flask_thread.daemon = True
    flask_thread.start()

    # Start the webview window
    window = webview.create_window("YouTube MP3 Converter", "http://127.0.0.1:5000")
    webview.start()

    # Une fois la fenêtre webview fermée, arrêter le serveur Flask
    print("Fenêtre webview fermée, arrêt du serveur Flask.")
    os._exit(0)
