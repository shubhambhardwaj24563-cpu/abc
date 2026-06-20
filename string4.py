text = "hello world"

print(text.find("world"))     # 6
print(text.index("world"))    # 6 (error if not found)
print(text.count("l"))        # 3
print(text.startswith("he"))  # True
print(text.endswith("d"))    # True
