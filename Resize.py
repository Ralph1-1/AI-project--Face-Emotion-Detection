from PIL import Image
import os

# 📂 Đường dẫn tới thư mục chứa ảnh 48x48 gốc
folder_path = r"C:/Users/vuhoa/OneDrive/Pictures/face_emotion_dataset/Surprise"  # sửa lại nếu cần

# 🔄 Kích thước mới để resize
target_size = (640, 640)  # Hoặc (416, 416), tùy vào YOLO bạn định dùng

# 🔁 Duyệt qua từng ảnh trong thư mục và resize
for file_name in os.listdir(folder_path):
    if file_name.lower().endswith(('.jpg', '.png')):
        file_path = os.path.join(folder_path, file_name)

        # Mở và resize ảnh
        img = Image.open(file_path).convert("RGB")
        resized_img = img.resize(target_size)

        # Ghi đè ảnh cũ
        resized_img.save(file_path)

print("✅ Hoàn tất resize và ghi đè ảnh.")
