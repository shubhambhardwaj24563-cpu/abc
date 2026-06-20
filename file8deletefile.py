import os
d=input("choose your file=")
if os.path.exists(d):
  os.remove(d)
  print("file deleted")
else:
  print("The file does not exist")