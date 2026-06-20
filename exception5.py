

def readnumber():
    try:
        num = int(input("Enter a number: "))
    except ValueError:
        print("Invalid input! Please enter an integer.")
    else:
        print("You entered:", num)
    finally:
        print("Function execution completed.")
readnumber()
