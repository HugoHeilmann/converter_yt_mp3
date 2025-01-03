# Converter YouTube to mp3

## Description

This program simplifies the conversion of YouTube videos into MP3 audio files, making it ideal for downloading music or podcasts on various devices (phone, computer, tablet, etc.).
It also supports bulk downloads: simply provide a list of YouTube URLs, and the program will process them all automatically, saving you time and effort.

## Installation

1. Installer Python

   - Téléchargez et installez [Python](https://www.python.org/downloads/)
   - Lord de l'installation, cochez l'option "Add Python to PATH" pour que Python soit accessible en ligne de commande.
   - Vérifiez l'installation en exécutant la commande suivante dans votre terminal :
     ```bash
     python --version
     ```

2. Installer `yt-dlp`

   - Ouvrez un terminal et installez le module `yt-dlp` en utilisant `pip` :
     ```bash
     pip install yt-dlp
     ```

3. Installer FFmpeg :

  - Téléchargez la version précompilée de [FFmpeg](https://www.gyan.dev/ffmpeg/builds/) (dossier ffmpeg-git-full.7z)
  - Extrayez l'archive téléchargée et placez le dossier `bin` de FFmpeg dans la variable d'environnement PATH de votre système.
  - Vérifiez que FFmpeg est correctement installé en utilisant la commande suivante dans votre terminal :
    ```bash
    ffmpeg -version
    ```
4. Télécharger le script :

  ```bash
  git clone https://github.com/HugoHeilmann/converter_yt_mp3.git
  ```
  ```bash
  cd converter_yt_mp3
  ```

5. Exécuter le programme :

   - Vous pouvez maintenant exécuter le script en fournissant une URL ou une liste d'URLs YouTube :
     ```bash
     python convert_yt_mp3.py
     ```
     ou
     ```bash
     python3 convert_yt_mp3.py
     ```
## Auteur

- [Hugo Heilmann](https://github.com/HugoHeilmann), étudiant en 4<sup>ème</sup> à Polytech' Nice-Sophia

## License

Ce projet est sous licence MIT. Voir le fichier [LICENSE](https://github.com/HugoHeilmann/converter_yt_mp3/blob/master/LICENSE) pour plus de détails.
