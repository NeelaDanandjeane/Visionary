import os
import shutil

path = input("Enter the folder path you want to organize: ")

#Check if the folder exists
if not os.path.exists(path):
    print("The folder does not exist!")
else:
    folders = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
        "Videos": [".mp4", ".mkv", ".avi"],
        "Audio": [".mp3", ".wav"],
        "Executables": [".exe", ".bat", ".msi"],
        "Archives": [".zip", ".rar", ".7z"]
    }

    for file in os.listdir(path):
        file_path = os.path.join(path, file)

        if os.path.isdir(file_path):
            continue

        _, ext = os.path.splitext(file)
        moved = False

        for folder_name, extensions in folders.items():
            if ext.lower() in extensions:
                folder_path = os.path.join(path, folder_name)
                if not os.path.exists(folder_path):
                    os.makedirs(folder_path)
                shutil.move(file_path, os.path.join(folder_path, file))
                moved = True
                break
        if not moved:
            others_path = os.path.join(path, "Others")
            if not os.path.exists(others_path):
                os.makedirs(others_path)
            shutil.move(file_path, os.path.join(others_path, file))

    print("Files organized successfully!")
