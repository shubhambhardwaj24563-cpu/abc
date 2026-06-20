#Write a program to reverse each row of a given 2D array.
a=[[1,2,3],[4,5,6],[7,8,9]]
for i in range(3):
    for j in range(3):
        print(a[i][j],end=" ")
    print()
     
    r=i%10
    s=s*10+r
    i=i/10   
