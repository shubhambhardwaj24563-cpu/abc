try:
    x=int(input("enter any no="))
    if x%2==0:
        print("even no=",x)
    raise ValueError("admin error=")
except:
        print("this is number is odd=error",x)
finally:
    print("hello")
    