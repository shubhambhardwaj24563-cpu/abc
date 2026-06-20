filesname = input("Enter file names (space separated): ").split()

for file in filesname:
    with open(file, 'w') as f:
        pass
    print(f"File '{file}' created")
