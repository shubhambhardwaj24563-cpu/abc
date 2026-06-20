with open("python/demo2.txt", "a") as f:
  f.write("Now the file has more content!")

#open and read the file after the appending:
with open("python/demo2.txt") as f:
  print(f.read())