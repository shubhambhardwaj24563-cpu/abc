# Program to sort each row of a 2D array in ascending order
a = [
    [3, 1, 2],
    [9, 5, 6],
    [8, 7, 4]
]

rows = len(a)
cols = len(a[0])



for i in range(rows):
    for j in range(cols):
        for k in range(j + 1, cols):
            if a[i][j] >a[i][k]:
                temp=a[i][j]
                a[i][j]=a[i][k]
                a[i][k]=temp

# Printing the sorted matrix
for i in range(rows):
    for j in range(cols):
        print(a[i][j], end=" ")
    print()
