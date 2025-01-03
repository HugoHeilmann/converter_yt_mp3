import yt_dlp

def convert_yt_mp3(url, destination, ffmpeg_path):
    try:
        options = {
            'format': 'bestaudio/best',
            'outtmpl': f'{destination}/%(title)s.%(ext)s',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'ffmpeg_location': ffmpeg_path,
        }
        with yt_dlp.YoutubeDL(options) as ydl:
            ydl.download([url])
        print("Téléchargement et conversion terminés.")
    except Exception as e:
        print(f"Erreur : {e}")

destination = input("Please enter the path where you want to put the mp3 files : ")
ffmpeg_path = input("Please enter your ffmpeg bin directory path : ")
many = input("Do you want to convert more than one video ? (y/n) ").upper()

if many == "Y":
    lst = []
    input_url = ""
    while input_url != "q":
        lst.append(input("Enter a new url (q to stop) : "))

    print("Processing download...")
    for url in lst:
        convert_yt_mp3(url, destination=destination, ffmpeg_path=ffmpeg_path)

else:
    url = input("Enter a url : ")
    convert_yt_mp3(url, destination=destination, ffmpeg_path=ffmpeg_path)