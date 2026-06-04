# from ultralytics import YOLO

# yolo = YOLO("yolov8n.pt", task="detect")
# results = yolo(source="./ultralytics/assets/bus.jpg")
# print(results)
import imageio_ffmpeg
import subprocess

ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

subprocess.run([
    ffmpeg_path,
    "-i", "./BVN.mp4",
    "-vf", "scale=960:540",
    "-crf", "23",
    "output.mp4"
])

print("压缩完成！")

