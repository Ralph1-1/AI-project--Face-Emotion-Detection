from roboflow import Roboflow
from ultralytics import YOLO
import os
#rf = Roboflow(api_key="qB2I7i6rv1PNU51f26g3")
#project = rf.workspace("ai-oyii6").project("ai-project-y60zj")
#version = project.version(1)
#dataset = version.download("yolov8")
#import requests
#model = YOLO('yolo8n.pt')
#model.train(data=f"{dataset.location}/data.yaml", epochs=10, imgsz=640)
# ========== 1. DOWNLOAD DATASET ==========
# Load mô hình đã train
model = YOLO('runs/detect/train21/weights/best.pt')

# Chạy đánh giá
metrics = model.val()

# ✅ Truy cập đúng thuộc tính từ metrics.box
precision = metrics.box.precision
recall = metrics.box.recall
f1_score = metrics.box.f1
mAP50 = metrics.box.map50
mAP50_95 = metrics.box.map

# Trung bình nếu có nhiều class
avg_precision = sum(precision) / len(precision)
avg_recall = sum(recall) / len(recall)
avg_f1 = sum(f1_score) / len(f1_score)

# In kết quả
print(f"\n📊 Evaluation Results:")
print(f"Precision: {avg_precision:.4f}")
print(f"Recall   : {avg_recall:.4f}")
print(f"F1 Score : {avg_f1:.4f}")
print(f"mAP@0.5  : {mAP50:.4f}")
print(f"mAP@0.5:0.95 : {mAP50_95:.4f}")

print("\n📋 Class-wise Metrics:")
for i, name in model.names.items():
    print(f"{name:<10} | Precision: {precision[i]:.2f} | Recall: {recall[i]:.2f} | F1: {f1_score[i]:.2f}")
