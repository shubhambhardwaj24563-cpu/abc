def odd(x):
       if(x%2==0):
        return "the number is even",x
       else:
        return "the number is odd",x
try:
    x=int(input("Enter the value "))
    n=odd(x)
    print(n)


except ValueError:
        print("Enter numerical value")
finally:
        print("the code is excecuted")

