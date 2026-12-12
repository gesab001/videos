import subprocess
import os

files = os.listdir()

for f in files:
    if f.endswith("mp4"):
        command = "ffmpeg -i "+ f +" -c:v libx264 -profile:v main -level 3.1 -pix_fmt yuv420p -crf 23 -preset medium -c:a aac -b:a 160k -movflags +faststart ./ipad-videos/" + f
        subprocess.call(command, shell=True)