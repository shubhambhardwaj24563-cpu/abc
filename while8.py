#find the age of number
c=0
c1=0
a=0
n=int(input("Enter the number "))
i=1
while(i<=n):
    x=int(input("Enter the age of persons  "))
    if(x>=50):
    
        c+=1
       
    else:
        c1+=1
        
    i+=1
print("total 50 above person is",c)

print("total 50 below person is",c1)
