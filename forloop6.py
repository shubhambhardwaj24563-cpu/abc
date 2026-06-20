n=int(input("enter no"))
s=0
c=0
for i in range(1,n+1,1):
    print(i)
    s=s+i
    c+=1
print("sum=",s)
print("count=",c)
avg=s/c
print("Average=",avg)