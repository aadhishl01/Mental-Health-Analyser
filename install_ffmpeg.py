import os
import zipfile
import shutil
import urllib.request
import sys

FFMPEG_URL = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
DEST_DIR = os.path.join(os.getcwd(), "backend", "ffmpeg")

def install_ffmpeg():
    if os.path.exists(DEST_DIR):
        print("FFmpeg directory already exists. Skipping download.")
        return

    print(f"Checking for FFmpeg...")
    zip_path = "ffmpeg.zip"
    
    if os.path.exists(zip_path):
        print(f"Found local {zip_path}. extracting...")
    else:
        print(f"Downloading FFmpeg from {FFMPEG_URL}...")
        try:
            urllib.request.urlretrieve(FFMPEG_URL, zip_path)
        except Exception as e:
            print(f"Failed to download: {e}")
            return

    print("Extracting...")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall("temp_ffmpeg")
    
    # Move the inner folder to DEST_DIR
    # The zip usually contains a root folder like 'ffmpeg-6.0-essentials_build'
    extracted_root = os.listdir("temp_ffmpeg")[0]
    shutil.move(os.path.join("temp_ffmpeg", extracted_root), DEST_DIR)
    
    # Cleanup
    # os.remove(zip_path) # Keep the zip file
    shutil.rmtree("temp_ffmpeg")
    
    print(f"FFmpeg installed to {DEST_DIR}")
    print("Please restart your backend server.")

if __name__ == "__main__":
    install_ffmpeg()
