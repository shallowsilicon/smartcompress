import os
import subprocess

BITRATE = "74"
while True:
    data = input ("Enter the path to the audio file (or exit to quit): ").strip().strip('"')
    if data == 'exit':
        break
    else:
        if os.path.isfile(data):
            output_file = os.path.splitext(data)[0] + "_converted.mp3"
            command = ["ffmpeg", "-y", "-i", data, "-vn", "-ac", "1", "-b:a", f"{BITRATE}k", output_file]
            subprocess.run(command)
            print(f"Converted file saved as: {output_file}")
        else:
            print("Invalid file path. Please try again.")
