from pathlib import Path

h = Path.home()
folder = h / "Documents"

txt_files = []

for file in folder.rglob("*.txt"):
    txt_files.append(file.stem)
txt_files.sort()

print(txt_files)

i, j = 0, 1

while j < len(txt_files):

    if txt_files[i] == txt_files[j]:
        print(f"Duplicate found at index {j}: {txt_files[i]}")

    i += 1
    j += 1