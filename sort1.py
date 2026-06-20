a = [7, 82, 2, 4, 6]

for i in range(5):
    for j in range(4 - i):
        if a[j] > a[j + 1]:
            t = a[j]
            a[j] = a[j + 1]
            a[j + 1] = t

for i in range(5):
    print(a[i])
