n=int(input("Enter the 1st value"))
m=int(input("Enter the 2nd value"))
o=str(input("Enter the operation"))
match(o):
    case '+':
        sum=n+m
        print("sum=",sum)
    case '-':
        sub=n-m
        print("subtract=",sub)
    case '*':
        mul=n*m
        print("multiply=",mul)
    case _:
        print("not supported")