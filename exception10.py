#for loop
def odd(x):
    if x % 2 == 0:
        return "The number is even", x
    else:
        return "The number is odd", x

try:
    n = int(input("Enter the limit: "))

    for i in range(1, n + 1):
         num = odd(i)
         print(num)

except ValueError:
    print("Enter numerical value")

finally:
    print("The code is executed")
