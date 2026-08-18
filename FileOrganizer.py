import shutil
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
            shutil.move