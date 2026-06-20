user=str(input("Enter the name"))
pwd=str(input("Enter the password"))
if(user=='admin' and pwd=='admin'):
    print("Welcome to Admin Panel")
elif(user=='teacher' and pwd=='123'):
    print("Welcome to teacher panel")
elif(user=='student' and pwd=='123'):
    print("Welcome to student panel")
