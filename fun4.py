#nested function
def sum(a,b):
    s=0
    s=a+b
    print("sum of two number is=",s)
    def even(x):
        if(x%2==0):
            print("even number ",x)
        else:
            print("odd number",x)
    x=int(input("Enter the number")) 
    even(x)
a=int(input("Enter the  value for sum"))
b=int(input("Enter the second value for sum "))
sum(a,b)