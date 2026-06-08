import os
import shutil
import random

source_dir = "PlantVillage"   
train_dir = "dataset/train"
val_dir = "dataset/val"

split_ratio = 0.8

os.makedirs(train_dir, exist_ok=True)
os.makedirs(val_dir, exist_ok=True)

for folder in os.listdir(source_dir):
    folder_path = os.path.join(source_dir, folder)

    if os.path.isdir(folder_path):
        images = os.listdir(folder_path)
        random.shuffle(images)

        split_index = int(len(images) * split_ratio)

        train_images = images[:split_index]
        val_images = images[split_index:]

        os.makedirs(os.path.join(train_dir, folder), exist_ok=True)
        os.makedirs(os.path.join(val_dir, folder), exist_ok=True)

        for img in train_images:
            shutil.copy(
                os.path.join(folder_path, img),
                os.path.join(train_dir, folder, img)
            )

        for img in val_images:
            shutil.copy(
                os.path.join(folder_path, img),
                os.path.join(val_dir, folder, img)
            )

print("Dataset split completed successfully!")
