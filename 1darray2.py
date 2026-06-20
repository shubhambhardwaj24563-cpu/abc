#find the average of even and odd

x=[1,2,3,4,5,6,7,8,9]
s=0
s1=0
avg=0
avg1=0
c=0
c1=0
for i in range(9):
    print(x[i])
    if(x[i]%2==0):
        c+=1
        s=s+x[i]    
    else:     
        c1+=1
        s1=s1+x[i]      
avg=s/c
avg1=s1/c1
print("the average of even number",avg)
print("the average of odd number",avg1)