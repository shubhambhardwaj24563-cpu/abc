#reverse order
s=0
n=int(input("Enter the number"))
i=n
while(i>0):
    r=i%10
    s=s*10+r
    i=i/10
print(s)