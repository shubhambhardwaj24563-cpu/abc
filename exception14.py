def table(t):
    lines = []
    for i in range(1, 11):
        lines.append(f"{t} x {i} = {t*i}")
    return "\n".join(lines)

try:
    n = int(input("Enter the number for table: "))
    tab=table(n)
    print(tab)

  
except ValueError:
    print("Invalid input! Please enter an integer.")
finally:
    print("Program finished.")
