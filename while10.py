#palindrome number not palindrome number

n=int(input("Enter the value"))
s=0
i=n
while(i>0):
    r=i%10
    s=s*10+r
    i=i//10

if(n==s):
    print("palindrome number",s)
else:
    print("not palindrome number",s)