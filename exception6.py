def divide(a, b):
    return a / b  # no try-except here

try:
    x=int(input("enter no="))
    y=int(input("enter no="))
    result = divide(x, y)
    print(result)
except ZeroDivisionError:
    print("Error: Division by zero occurred.")
