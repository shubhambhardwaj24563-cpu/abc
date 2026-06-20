import os

folder = input("Enter folder name: ")

if os.path.exists(folder):
    os.chdir(folder)
    print("Now in:", os.getcwd())
else:
    print("Folder not found")
