#table function
def table(a):
    for i in range(1,10+1,):
     print(f"{a} * {i} = {a*i}")
a=int(input("Enter the number "))
table(a)
