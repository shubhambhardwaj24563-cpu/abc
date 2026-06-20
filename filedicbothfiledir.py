import os

folder = input("Enter folder name = ")
path = os.path.join("D:\\", folder)

files = []
folders = []

for item in os.listdir(path):
    full_path = os.path.join(path, item)

    if os.path.isfile(full_path):
        files.append(item)
    elif os.path.isdir(full_path):
        folders.append(item)

print("Files:")
print("\n".join(files))

print("\nFolders:")
print("\n".join(folders))
