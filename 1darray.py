x=[7,5,2,9,1]
s=0
c=0
for i in range(5):
    print(x[i])
    s=s+x[i]
    c=c+1
print("sum=",s)
print("count=",c)
avg=s/c
print("Average=",avg)