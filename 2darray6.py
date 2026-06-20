#Write a program to print the boundary elements of a 2D array.

a=[[1, 2, 3, 4],[5, 6, 7, 8],[9,10,11,12],[13,14,15,16]]

rows = len(a)
cols = len(a[0])

for i in range(rows):
    for j in range(cols):
        if i == 0 or i == rows-1 or j == 0 or j == cols-1:
            print(a[i][j], end=" ")
        else:
            print("  ", end=" ")
    print()
