import os
import cv2
import numpy as np
from PIL import Image
from roboflow import Roboflow
from ultralytics import YOLO
import supervision as sv
import matplotlib.pyplot as plt

# ========== 1. DOWNLOAD DATASET ==========
rf = Roboflow(api_key="qB2I7i6rv1PNU51f26g3")
project = rf.workspace("ai-oyii6").project("ai-project-y60zj")
version = project.version(1)
dataset = version.download("yolov11")

# ========== 2. LOAD MODEL ==========
model = YOLO("runs/detect/train20/weights/best.pt")  # Đã train sẵn

# ========== 3. TESTING IN FOLDER  ==========
folder_path = "C:/Users/vuhoa/OneDrive/Pictures/Test AI"

# Custom annotator 
box_annotator = sv.BoxAnnotator()
label_annotator = sv.LabelAnnotator(
    text_color=sv.Color.WHITE,  
    text_scale=1.5,             
    text_thickness=3           
)

for filename in os.listdir(folder_path):
    if filename.lower().endswith(('.jpg', '.png')):
        img_path = os.path.join(folder_path, filename)
        image = cv2.imread(img_path)
        result = model.predict(image, conf=0.25)[0]

        detections = sv.Detections.from_ultralytics(result)

        labels = [
            f"{model.model.names[class_id]} ({conf:.2f})"
            for class_id, conf in zip(detections.class_id, detections.confidence)
        ]

        # Vẽ khung và nhãn
        annotated_image = box_annotator.annotate(scene=image.copy(), detections=detections)
        annotated_image = label_annotator.annotate(scene=annotated_image, detections=detections, labels=labels)

        # Hiển thị kết quả từng ảnh
        plt.figure(figsize=(6, 6))
        plt.imshow(cv2.cvtColor(annotated_image, cv2.COLOR_BGR2RGB))
        plt.title("Predicted Image")
        plt.axis("off")
        plt.show()

# ========== 4. TEST REALTIME WEBCAM ==========
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Không mở được webcam.")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    result = model.predict(frame, conf=0.3)[0]
    detections = sv.Detections.from_ultralytics(result)

    labels = [
        f"{model.model.names[class_id]} ({conf:.2f})"
        for class_id, conf in zip(detections.class_id, detections.confidence)
    ]

    annotated_frame = box_annotator.annotate(scene=frame.copy(), detections=detections)
    annotated_frame = label_annotator.annotate(scene=annotated_frame, detections=detections, labels=labels)

    cv2.imshow("Webcam - Face Emotion Detection", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
