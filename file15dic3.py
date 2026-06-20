import os

path = r"D:\dec python"

folders = []
for item in os.listdir(path):
    if os.path.isdir(os.path.join(path, item)):
        folders.append(item)

print(folders)
print("\n".join(folders))
