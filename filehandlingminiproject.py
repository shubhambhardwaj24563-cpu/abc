import os

FILE = "contacts.txt"

def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    with open(FILE, "a") as f:
        f.write(f"{name},{phone}\n")
    print("Contact added.\n")

def display_contacts():
    if not os.path.exists(FILE):
        print("No contacts found.\n")
        return
    with open(FILE, "r") as f:
        print("Contacts:")
        for line in f:
            name, phone = line.strip().split(",")
            print(f"Name: {name}, Phone: {phone}")
    print()

def search_contact():
    if not os.path.exists(FILE):
        print("No contacts found.\n")
        return
    query = input("Enter name to search: ").strip().lower()
    found = False
    with open(FILE, "r") as f:
        for line in f:
            name, phone = line.strip().split(",")
            if query in name.lower():
                print(f"Found: Name: {name}, Phone: {phone}")
                found = True
    if not found:
        print("No contact found with that name.\n")
    else:
        print()

def delete_contact():
    if not os.path.exists(FILE):
        print("No contacts found.\n")
        return
    query = input("Enter exact name to delete: ").strip()
    lines = []
    deleted = False
    with open(FILE, "r") as f:
        for line in f:
            name, phone = line.strip().split(",")
            if name == query:
             deleted = True      # mark as deleted
            else:
             lines.append(line)  # keep the contact

    if deleted:
        with open(FILE, "w") as f:
            f.writelines(lines)
        print("Contact deleted.\n")
    else:
        print("Contact not found.\n")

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

if __name__ == "__main__":
    main()
