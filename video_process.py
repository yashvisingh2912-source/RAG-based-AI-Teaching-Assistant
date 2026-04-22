import os
import subprocess

files = os.listdir("videos")
for file in files:
    name,ext=file.split(".")
    parts = name.split("lec")
    file_name = parts[1]
    # print(f"lec{file_name}")
    print(f"Processing: {file} -> lec{file_name}.mp3")
    subprocess.run(['ffmpeg','-i',f"videos/{file}",f"audios/lec{file_name}.mp3"])