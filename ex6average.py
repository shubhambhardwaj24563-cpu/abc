eng=int(input("Enter the marks of English="))
maths=int(input("Enter the marks of Maths="))
hindi=int(input("Enter the marks of Hindi="))

sum=eng+maths+hindi
avg=sum/3

if(avg>=80):
    print("A grade")
elif(avg>=70):
    print("B grade")
elif(avg>=60):
    print("C grade")
elif(avg>=50):
    print("D grade")
else:
    print("E grade")

    