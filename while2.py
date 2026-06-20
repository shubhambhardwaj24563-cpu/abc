#arstrong and notarmstrong

n=int(input("Enter the value  "))
s=0
i=1
while i>n:

    r=i%10
    s=s+r*r*r
    i=i/10
if(s==n):
    print("armstrong number")
else:
    print("not armstrong number")