class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def divide(self):
        try:
            result = self.a / self.b
            return f"Result: {result}"
        except ZeroDivisionError:
            return "Error: Cannot divide by zero."
        except TypeError:
            print("Error: Invalid data type.")
        finally:
            print("Division operation attempted.")
# Object creation
try:
    x= int(input("Enter first number: "))
    y = int(input("Enter second number: "))

    calc = Calculator(x, y)
    print(calc.divide())

except ValueError:
    print("Error: Please enter valid integers.")
