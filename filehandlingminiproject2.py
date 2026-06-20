import os
file=input("wave.txt")
def addcontact():
    name=input("Enter your name").strip()
    mobileno=(input("Enter the mobile no")).strip()
    with open(file,"a") as f:
        f.write(f"{name},{mobileno}\n")

"""
def showallcontact():
   print()
def searchcontact():
   if not os.path.exists(file):
      
    print()
def deleteconatct():
   print()"""




def main():
    while True:
        print("Contact book menu")
        print("1:Add contact")
        print("2:Show All Contact")
        print("3:Search Contact")
        print("4:Delete Contact")
        print("5:Exit")

        choice = input("Enter the choice (1-5): ").strip()
        print()

        match choice:
            case "1":
                addcontact()
         
            case _:
                print("Invalid choice\n")

if __name__ == "__main__":
    main()