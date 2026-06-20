def division(a,b):

    return a / b


try:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        result = division(a,b)
        print(result)
    
except ZeroDivisionError:
    print( "Error: Cannot divide by zero")

except ValueError:
      print("Error: Enter valid numbers") 

finally:
        print("Division program executed")


