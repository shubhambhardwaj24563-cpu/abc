#Write a program to compare two numbers and print the greater number.
a=int(input("Enter the 1st value="))
b=int(input("Enter the 2nd value="))
if(a>b):
    print("1st value is greater=",a)
elif(b>a):
    print("2nd value is greater=",b)
else:
    print("Both are equals",a,b)