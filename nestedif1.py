#Write a program to check whether a number is:Greater than 100
#If yes, check whether it is even or odd
#(Using nested if)

val=int(input("Enter the value="))

if(val>=100):
    print("the number is greater than 100=",val)
    if(val%2==0):
     print("the number is greater than 100 and even no=",val)
    else:
     print("the number is greater than 100 and odd no",val)
else:
    print("number is less than 100=",val)
  