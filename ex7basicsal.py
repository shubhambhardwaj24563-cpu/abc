sal=int(input("Enter the basic salary="))
if(sal>=50000):
    b=sal*25/100
    print("25 bonous=",b)
elif(sal>=40000):
    b=sal*15/100
    print(" 15 bonous=",b)
elif(sal>=30000):
    b=sal*10/100
    print(" 10 bonous=",b)
else:
    b=sal*5/100
    print("5 bonous=",b)