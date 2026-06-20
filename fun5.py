#Armstrong numbers
def arm(i):
    
    for n in range(1,i,1):
        s=0
        for digit in str(n):
            d=int(digit)
            s=s+d*d*d
            if(s==n):
                print("Armstrong number ",s)
            else:
                print("not armstrong number",n)

i=int(input("Enter the number"))
arm(i)
    


