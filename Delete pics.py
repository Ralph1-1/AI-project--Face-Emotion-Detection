import os
from PIL import Image
import imagehash
from tqdm import tqdm
import shutil

# Đường dẫn chứa ảnh gốc
input_folder = r"C:/Users/vuhoa/OneDrive/Pictures/AI/Train/Surprise"  # ← Đổi đường dẫn cho đúng
output_folder = r"C:/Users/vuhoa/OneDrive/Pictures/New Ai pics/Surprise"  # ← Thư mục ảnh đã lọc

# Tạo thư mục đầu ra nếu chưa có
os.makedirs(output_folder, exist_ok=True)

# Lưu trữ hash để so sánh
hashes = {}
selected_images = []

# Đọc và hash từng ảnh
for filename in tqdm(os.listdir(input_folder)):
    if filename.lower().endswith((".jpg", ".jpeg", ".png", ".bmp")):
        image_path = os.path.join(input_folder, filename)
        try:
            with Image.open(image_path) as img:
                img_hash = imagehash.phash(img)
                is_duplicate = False

                # So sánh với hash đã lưu
                for h in hashes:
                    if abs(img_hash - h) < 5:  # Ngưỡng giống nhau (có thể điều chỉnh)
                        is_duplicate = True
                        break

                if not is_duplicate:
                    hashes[img_hash] = filename
                    selected_images.append(image_path)

                if len(selected_images) >= 2000:
                    break

        except Exception as e:
            print(f"Error loading {filename}: {e}")

# Sao chép ảnh đã chọn sang thư mục mới
for i, image_path in enumerate(selected_images):
    filename = f"img_{i+1:04}.jpg"
    shutil.copy(image_path, os.path.join(output_folder, filename))

print(f"✅ Đã lọc xong: giữ lại {len(selected_images)} ảnh tại {output_folder}")
