#sum of digit of number

n = input("Enter a number: ")

s = 0
for digit in n:
    s = s + int(digit)

print("Sum of digits =", s)
