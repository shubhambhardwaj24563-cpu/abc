try:
    x=int(input("enter any no="))
    if x%2==0:
        print("even no=",x)
    else:
         print("odd number=",x)
    
except ValueError:
        print("invalid no")
finally:
    print("code in executed")
    