import os
import shutil
from pathlib import Path

# Define the architecture of your organized directory
DIRECTORY_MAP = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Media": [".mp4", ".mp3", ".mov", ".wav"],
    "Archives": [".zip", ".tar", ".rar", ".gz"],
    "Code": [".py", ".cpp", ".java", ".html", ".css", ".js"]
}

def sanitize_directory(target_path):
    target = Path(target_path)
    if not target.exists():
        print(f"❌ Error: The path '{target_path}' does not exist.")
        return

    print(f"🧹 Sanitizing: {target.absolute()}...")

    for file_path in target.iterdir():
        if file_path.is_dir():
            continue  # Skip folders

        file_extension = file_path.suffix.lower()
        
        for category, extensions in DIRECTORY_MAP.items():
            if file_extension in extensions:
                # Create the category folder if it doesn't exist
                dest_folder = target / category
                dest_folder.mkdir(exist_ok=True)
                
                # Move the file
                shutil.move(str(file_path), str(dest_folder / file_path.name))
                print(f"✅ Moved: {file_path.name} → {category}/")
                break

if __name__ == "__main__":
    # You can change '.' to any path you want to clean up!
    sanitize_directory('.')
    print("\n✨ Directory Sanitization Complete!")
