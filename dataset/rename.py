import os

folder_path = "images"

files = os.listdir(folder_path)

count = 1

for file in files:
    if file.endswith(".jpg") or file.endswith(".png") or file.endswith(".webp") or file.endswith(".jpeg") or file.endswith(".avif") or file.endswith(".bmp")or file.endswith(".gif"):
        old_path = os.path.join(folder_path, file)
        new_name = f"img{count}.jpg"
        new_path = os.path.join(folder_path, new_name)

        os.rename(old_path, new_path)
        count += 1