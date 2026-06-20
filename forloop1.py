#find the average of even and odd
n=int(input("Enter the number"))
c1=0
c2=0
s=0
s1=0
for i in range(1,n+1):
    print(i)
    if(i%2==0):
     c1+=1
     s=s+i
     
    else:
     c2+=1
     s1=s1+i
     
avg=s/c1
avg1=s1/c2
print("even average",avg)
print("odd average",avg1)


    
