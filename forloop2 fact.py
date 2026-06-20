#factorial

n=int(input("Enter the factorial no  "))
f=1
for i in range(n,0,-1):
    print(i)
    f=f*i
print("factorial= ",f)   