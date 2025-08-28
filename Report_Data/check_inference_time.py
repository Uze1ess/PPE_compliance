from ultralytics import YOLO
import cv2
import time

model = YOLO("yolov10m_8_2.pt")

# Đường dẫn tới video
video_path = "./test_dataset/busy-roof-construction-SBV-300154131-preview.mp4"

# Mở video
cap = cv2.VideoCapture(video_path)

total_time = 0
frame_count = 0

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    start_time = time.time()
    results = model(frame)
    end_time = time.time()

    inference_time = (end_time - start_time) * 1000  # ms
    total_time += inference_time
    frame_count += 1

cap.release()

average_time = total_time / frame_count if frame_count > 0 else 0

print(f"Số frame đã xử lý: {frame_count}")
print(f"Thời gian suy luận trung bình: {average_time:.2f} ms/frame")