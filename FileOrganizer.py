import shutil
from pathlib import Path


h = Path.home()
folder = h/"Downloads"
(folder/"pdfdocs").mkdir(exist_ok=True)
(folder/"images").mkdir(exist_ok=True)

image_extensions = ['.png', '.img', '.jpg', '.jpeg']
file_extensions = ['.docx', '.pdf', '.txt']

for files in folder.iterdir():
    if files.is_file() and files.suffix.lower() == '.img' :
        shutil.move(files, folder/"images")
    elif files.is_file() and files.suffix.lower() == '.docx':
        shutil.move(files, folder/"pdfdocs")