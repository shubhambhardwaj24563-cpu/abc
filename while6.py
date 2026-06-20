#fabonacci series
n=int(input("Enter the factorial number  "))

i=1
a=0
b=1
print(a)
print(b)
while(i<=n-2):
    c=a+b
    a=c
    i+=1
    print(c)
    