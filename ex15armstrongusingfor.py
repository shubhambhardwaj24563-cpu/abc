
i=int(input("enter no="))
for n in range(1,i,1):
 s = 0
 for digit in str(n):
    d = int(digit)
    s = s + d * d * d

 if s == n:
    print("Armstrong number", s)

