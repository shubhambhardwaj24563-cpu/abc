#Write a program to check whether a person is eligible to vote (age ≥ 18).#
name=(input("Enter the name of person="))
age=int(input("Enter the age of person="))

if(age>=18):
    print(name,"you are eligible to vote")
else:
     print(name,"you are not eligible to vote")