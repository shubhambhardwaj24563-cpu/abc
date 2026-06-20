def pal(n):

 s=0
 i=n
 while i>0:
    r=i%10
    s=s*10+r
    i=i//10
 if(n==s):
     print("pallindrome number",s)
 else:
       print("not pallindrome number",n)
n=int(input("Enter the value  "))
pal(n)