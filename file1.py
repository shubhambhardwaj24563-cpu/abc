f = open("python/demo1.txt")
print(f.read())

with open("python/demo1.txt") as f:
  print(f.read(10))

with open("python/demo1.txt") as x:
  print(x.readline())

file = open("python/demo1.txt", "r")

for line in file:
    print(line)

file.close()