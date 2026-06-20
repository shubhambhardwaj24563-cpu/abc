import os

folders = input("Enter folder names (space separated): ").split()

for folder in folders:
    os.mkdir(folder)
    print(f"Directory '{folder}' created!")
