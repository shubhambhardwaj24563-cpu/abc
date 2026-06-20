#sum of diagnal 
a=[[2,3,4],[2,5,6]]
s=0
for i in range(2):
    for j in range(3):
        print(a[i][j],end=" ")
        if(i==j): 
            
           s=int(s)+int(a[i][j])
    print()

print("sum",s)