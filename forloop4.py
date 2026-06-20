#armstrong and notarmstrong
n = int(input("Enter the number: "))
s = 0

for digit in str(n):
    r = int(digit)
    s = s + r*r*r

if s == n:
    print("Armstrong number", s)
else:
    print("Not Armstrong number", n)


    
    