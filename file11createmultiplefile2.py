filesname = input("Enter file names: ").split()

for file in filesname:
    with open(file, 'a') as f:

        h=input("Enter your content=")
        f.write(h +" ")
    print(f"File '{file}' created with content")
