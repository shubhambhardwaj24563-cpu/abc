#Write a program to calculate and display the sum of each row in a 2D array.

a=[[1,2,3],[5,7,8],[4,5,7]]
s=0
for i in range(3):
    for j in range(3):
        print(a[i][j],end=" ")
        if(i==1):
         s=int(s)+a[i][j]
    print()
print("sum of row wise",s)      






