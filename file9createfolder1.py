import os
# Specify the path for the directory

folder=input("Enter folder name=")
path = folder
# Create a new single directory
os.mkdir(path)
print("Directory '%s' created!" % path)