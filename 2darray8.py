# Program to check whether two matrices are equal

a = [
    [1, 2, 3],
    [4, 5, 6]
]

b = [
    [1, 2, 3],
    [4, 5, 6]
]

rows_a = len(a)
cols_a = len(a[0])
rows_b = len(b)
cols_b = len(b[0])

# First check if dimensions are same
if rows_a != rows_b or cols_a != cols_b:
    print("Matrices are not equal")
else:
    equal = True
    for i in range(rows_a):
        for j in range(cols_a):
            if a[i][j] != b[i][j]:
                equal = False
                break
        if not equal:
            break

    if equal:
        print("Matrices are equal")
    else:
        print("Matrices are not equal")
