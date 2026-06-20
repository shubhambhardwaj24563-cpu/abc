class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        try:
            return f"Addition: {self.a + self.b}"
        except TypeError:
            return "Error: Invalid data type."
        finally:
            print("Addition attempted.")

    def subtract(self):
        try:
            return f"Subtraction: {self.a - self.b}"
        except TypeError:
            return "Error: Invalid data type."
        finally:
            print("Subtraction attempted.")

    def multiply(self):
        try:
            return f"Multiplication: {self.a * self.b}"
        except TypeError:
            return "Error: Invalid data type."
        finally:
            print("Multiplication attempted.")

    def divide(self):
        try:
            return f"Division: {self.a / self.b}"
        except ZeroDivisionError:
            return "Error: Cannot divide by zero."
        except TypeError:
            return "Error: Invalid data type."
        finally:
            print("Division attempted.")


# Loop for multiple operations
while True:
    try:
        print("\n--- Simple Calculator ---")
        x = int(input("Enter first number: "))
        y = int(input("Enter second number: "))

        calc = Calculator(x, y)

        print(calc.add())
        print(calc.subtract())
        print(calc.multiply())
        print(calc.divide())

    except ValueError:
        print("Error: Please enter valid integers.")

    # Ask user if they want to continue
    choice = input("\nDo you want to continue? (y/n): ")
    if choice.lower() != 'y':
        print("Program ended.")
        break
