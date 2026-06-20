n=int(input("Enter the user value="))
match(n):
    case 1:
        print("Welcome to admin pannel=")
        y=int(input("Enter the admin number="))
        match(y):
            case 1:
                print("admin 1")
                print("password=admin1@xyz")
            case 2:
                print("admin 2")
                print("password=admin2@bcdef")
            case 3:
                print("admin 3")
                print("password=admin3@xzy")
            case _:
                print("not found")
    case 2:
        print("welcome to student pannel=")
        y=int(input("Enter the student number="))
        match(y):
            case 1:
                print("student 1")
                print("password=student1xyz")
            case 2:
                print("student 2")
                print("password=student2abcd")
            case 3:
                print("student 3")
                print("password=student3nmop")
            case _:
                print("not found")
    case 3:
        print("Welcome to Teacher pannel=")
        y=int(input("Enter the Teacher number="))
        match(y):
            case 1:
                print("Teacher 1")
                print("password=Teacher1xyz")
            case 2:
                print("Teacher 2")
                print("password=Teacher2abcd")
            case 3:
                print("Teacher 3")
                print("password=Teacher3nmop")
            case _:
                print("not found")
    case _:
        print("not found")

