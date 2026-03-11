import os
import random
import shutil

# source folders
images_folder = "images"
labels_folder = "labels"

# destination folders
train_images = "datasets/images/train"
val_images = "datasets/images/val"
train_labels = "datasets/labels/train"
val_labels = "datasets/labels/val"

# create folders if not exist
os.makedirs(train_images, exist_ok=True)
os.makedirs(val_images, exist_ok=True)
os.makedirs(train_labels, exist_ok=True)
os.makedirs(val_labels, exist_ok=True)

# read all images
images = [f for f in os.listdir(images_folder) if f.endswith((".jpg",".png",".jpeg"))]

print("Total images found:", len(images))

# shuffle images
random.shuffle(images)

# split ratio
split_ratio = 0.8
split_index = int(len(images) * split_ratio)

train_set = images[:split_index]
val_set = images[split_index:]

# copy train files
for img in train_set:
    label = os.path.splitext(img)[0] + ".txt"

    shutil.copy(os.path.join(images_folder, img), train_images)

    if os.path.exists(os.path.join(labels_folder, label)):
        shutil.copy(os.path.join(labels_folder, label), train_labels)

# copy validation files
for img in val_set:
    label = os.path.splitext(img)[0] + ".txt"

    shutil.copy(os.path.join(images_folder, img), val_images)

    if os.path.exists(os.path.join(labels_folder, label)):
        shutil.copy(os.path.join(labels_folder, label), val_labels)

print("Dataset split completed successfully!")