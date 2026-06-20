files = input("Enter file names: ").split()

for file in files:
    with open(file, 'w') as f:
        f.write("Hello, this is a new file\n")
    print(f"File '{file}' created with content")
