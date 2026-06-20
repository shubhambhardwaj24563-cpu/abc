a = [[7, 82, 2], [12,4, 6],[88,23,1]]

for i in range(3):
    for j in range(3):
     for k in range(2 - j):
           if a[i][k] > a[i][k + 1]:
             
             t=a[i][k]
             a[i][k]=a[i][k + 1]
             a[i][k + 1]=t
           

for i in range(3):
    for j in range(3):
       print(a[i][j],end=" ")
    print()
