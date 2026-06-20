import os

# Step 1: Create a folder
os.mkdir("folderhello")

# Step 2: Create nested folders
os.makedirs("aa/bb/cc")

# Step 3: List files and folders in current directory
print("List of files:", os.listdir("."))

# Step 4: Show current working directory
print("Current Directory:", os.getcwd())

# Step 5: Change directory
os.chdir("folderhello")

# Step 6: Show new working directory
print("After changing directory:", os.getcwd())
print("List of files:", os.listdir("."))