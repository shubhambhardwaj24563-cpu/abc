n=int(input("enter no="))
a=0
b=1
print(a,b,sep="\n")
for i in range(1,n-2+1,1):
 c=a+b
 a=b
 b=c
 print(c)
