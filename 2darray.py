a=[[5,6],[7,8]]
s=0
for i in range(2):
    for j in range(2):
        print(a[i][j],end=" ")
        s=s+a[i][j]
    print()
print("sum=",s)