thislist = ["banana", "Orange", "Kiwi", "cherry"]


# Sort descending (case-insensitive)
thislist.sort(key=str.lower, reverse=True)
print(thislist)
