import os
folder = input("Enter folder name = ")
path = os.path.join("D:\\", folder)

files = []
for item in os.listdir(path):
    if os.path.isfile(os.path.join(path, item)):
        files.append(item)

print(files)
