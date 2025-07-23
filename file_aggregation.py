import os
import shutil

source = input("Enter source path: ")
destination = input("Enter destination path: ")
file_ext = input("Enter file extension (example: txt): ")

if not os.path.exists(source):
    print("Source folder does not exist!")
    exit()

target_folder = os.path.join(destination, file_ext)
os.makedirs(target_folder, exist_ok=True)

for file in os.listdir(source):
    if file.endswith("." + file_ext): 
        full_path = os.path.join(source, file)
        if os.path.isfile(full_path):
            shutil.move(full_path, os.path.join(target_folder, file))

print(f"All .{file_ext} files moved to {target_folder}")
