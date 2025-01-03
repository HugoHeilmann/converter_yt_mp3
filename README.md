# Converter YouTube to mp3

## Description

This program simplifies the conversion of YouTube videos into MP3 audio files, making it ideal for downloading music or podcasts on various devices (phone, computer, tablet, etc.).
It also supports bulk downloads: simply provide a list of YouTube URLs, and the program will process them all automatically, saving you time and effort.

## Installation

1. Download Python

   - Download and install [Python](https://www.python.org/downloads/)
   - Installation wizard, check the 'Add Python to PATH' option so that Python is accessible from the command line.
   - Verify the installation by running the following command in your terminal : 
     ```bash
     python --version
     ```

2. Download `yt-dlp`

   - Open a terminal and install the `yt-dlp` module using `pip` : 
     ```bash
     pip install yt-dlp
     ```

3. Download FFmpeg :

  - Download the precompiled version of [FFmpeg](https://www.gyan.dev/ffmpeg/builds/)  (the ffmpeg-git-full.7z folder).
  - Extract the downloaded archive and add the `bin` folder of FFmpeg to your system's PATH environment variable.
  - Verify that FFmpeg is correctly installed by using the following command in your terminal : 
    ```bash
    ffmpeg -version
    ```
4. Download the script : 

  ```bash
  git clone https://github.com/HugoHeilmann/converter_yt_mp3.git
  ```
  ```bash
  cd converter_yt_mp3
  ```

5. Run the program :

   - You can now run the script by providing a YouTube URL or a list of YouTube URLs :
     ```bash
     python convert_yt_mp3.py
     ```
     ou
     ```bash
     python3 convert_yt_mp3.py
     ```
## Auteur

- [Hugo Heilmann](https://github.com/HugoHeilmann), 4<sup>th</sup> year student at Polytech' Nice-Sophia

## License

This project is licensed under the Apache License 2.0. See the [LICENSE](https://github.com/HugoHeilmann/converter_yt_mp3/blob/master/LICENSE) file for more details.
