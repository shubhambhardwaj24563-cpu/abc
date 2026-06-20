import os

path = "python\module"

if os.path.exists(path):
    os.chdir(path)
    print("Now in:", os.getcwd())
else:
    print("Folder not found")
                                      