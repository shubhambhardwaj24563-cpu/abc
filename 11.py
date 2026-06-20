import os

FILE = "contacts.txt"

def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    with open(FILE, "a") as f:
        f.write(f"{name},{phone}\n")
    print("Contact added.\n")

def main():
    while True:
        print("Contact Book Menu")
        print("1. Add Contact")
        print("2. Display All Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter choice (1-5): ").strip()
        print()
        if choice == "1":
             add_contact()
        elif choice == "2":
            display_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "main":
    main()
