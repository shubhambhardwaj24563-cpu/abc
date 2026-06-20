def show(a,b):

    if(a>b):
      print("1st value is greater=",a)
    elif(b>a):
      print("2nd value is greater=",b)
    else:
      print("Both are equals",a,b)
a=int(input("enter no="))
b=int(input("enter no="))
show(a,b)