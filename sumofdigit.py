s=0
n=int(input("enter any no="))
i=n
while(i>0):
    r=i%10
    s=s+r
    i=i//10
print("sum of digit=",s)