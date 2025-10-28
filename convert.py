from PIL import Image
import os

input_folder = "input_png"
output_folder = "output_webp"

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.lower().endswith(".png"):
        img_path = os.path.join(input_folder, filename)
        img = Image.open(img_path).convert("RGBA")

        output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".webp")
        img.save(output_path, "WEBP", lossless=False, quality=95, method=6)
        print(f"✅ {filename} → {os.path.basename(output_path)}")

print("Готово!")
input("Нажми Enter для выхода...")
