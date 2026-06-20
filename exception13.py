def factorial(x):
    fact = 1
    for i in range(x,0,-1):
        fact *= i
    return fact, x

try:
    n = int(input("Enter the limit: "))
    for i in range(n,0,-1):
        num = factorial(i)
        print(f"Factorial of {num}")

except ValueError:
    print("Please enter a valid number!")

finally:
    print("Execution completed.")
