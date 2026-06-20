#sum of digit number

n=int(input("Enter a number: "))

s=0
i=n
while (i>0):
    
    r=int(i)%10
    s=s+r
    i=int(i)/10
print("Sum of digits =",s)
