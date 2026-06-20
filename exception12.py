def atm(amount, balance=5000):
    if amount > balance:
        return "Error: Insufficient balance"
    else:
        balance -= amount
        return f"Remaining balance: {balance}"

try:
    amount = int(input("Enter withdrawal amount: "))
    x=atm(amount)
    print(x)
except ValueError:
    print("Error: Enter a valid amount")
finally:
    print("ATM program executed")
