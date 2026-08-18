cimport shutil
from pathlib import Path


h = Path.home()
folder = h/"Downloads"
(folder/"Documents").mkdir(exist_ok=True)
(folder/"Images").mkdir(exist_ok=True)
(folder/"Videos").mkdir(exist_ok=True)
(folder/"Audio").mkdir(exist_ok=True)
(folder/"Codes Source").mkdir(exist_ok=True)
(folder/"Files").mkdir(exist_ok=True)

image_extensions = ['.png', '.img', '.jpg', '.jpeg', '.svg', '.gif', '.webp']
doc_extensions = ['.docx', '.pdf', '.txt', '.doc', '.odt']
video_extensions = ['.mp4', '.mov', ',mki', '.webm']
audio_extensions = ['.mp3', '.wav', '.flac', '.m4a']
codesource_extensions = ['.py', '.json', '.sql', '.js', '.html', '.css']
file_extensions = ['.xlsx', '.xls', '.csv', '.ppt', '.pptx', '.log']

for files in folder.iterdir():
    if files.is_dir():
        continue
    else:
        if files.suffix.lower() in image_extensions:
            shutil.move(files, folder/"Images")
        if files.suffix.lower() in doc_extensions:
            shutil.move(files, folder/"Documents")
        if files.suffix.lower() in video_extensions:
            shutil.move(files, folder/"Videos")
        if files.suffix.lower() in audio_extensions:
            shutil.move(files, folder/"Audio")
        if files.suffix.lower() in codesource_extensions:
            shutil.move(files, folder/"Codes Source")
        if files.suffix.lower() in file_extensions:
            shutil.move(files, folder/"Files")
        