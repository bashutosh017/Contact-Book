import json
import os

filename = "Contact_book.json"

# Load contacts
if os.path.exists(filename):
    with open(filename, 'r') as file:
        try:
            contact_book = json.load(file)
        except json.JSONDecodeError:
            contact_book = {}
else:
    contact_book = {}


def save_contacts():
    with open(filename, "w") as file:
        json.dump(contact_book, file, indent=4)


def add_contact():
    name = input("Enter the Name of the person: ").strip()

    while True:
        number_p = input("Enter the phone number: ").strip()

        if len(number_p) == 10 and number_p.isdigit():

            if number_p in contact_book.values():
                print("Error! Number already exists.")
                return

            contact_book[name] = number_p
            save_contacts()

            print(f"{name} added successfully!")
            break

        else:
            print("Invalid number! Please enter a 10-digit number.")


def remove_contact(search_name):

    if search_name in contact_book:

        print(f"Deleting: {search_name} - {contact_book[search_name]}")

        confirm = input("Are you sure? (y/n): ").lower()

        if confirm == 'y':
            contact_book.pop(search_name)
            save_contacts()
            print("Contact deleted successfully!")

    else:
        print(f"No contact found with name '{search_name}'.")


def view_contacts():

    if not contact_book:
        print("No contacts found.")
        return

    print("\n---- Contact List ----")

    for name, number in contact_book.items():
        print(f"{name} : {number}")


if __name__ == '__main__':

    print("Welcome to your Contact Book")

    while True:

        print("""
1. Add Contact
2. Remove Contact
3. View Contacts
4. Exit
""")

        try:
            option = int(input("Enter the option: "))

            if option == 1:
                add_contact()

            elif option == 2:
                search_name = input("Enter name to remove: ")
                remove_contact(search_name)

            elif option == 3:
                view_contacts()

            elif option == 4:
                print("Exiting Contact Book...")
                break

            else:
                print("Enter a valid option.")

        except ValueError:
            print("Please enter integers only.")