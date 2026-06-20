#Write a program to check whether a person is eligible for a job:Age ≥ 21
#If eligible, check whether experience ≥ 2 years
age=int(input("Enter the your age"))

if(age>=21):
    print("you are eligible")
    exp=int(input("years of experience you have"))
if(exp>=2):
    print("you are eligible")
else:
    print("you are not eligible")