"""Task 2: Phone book using a dictionary, functions and a repeating menu."""

contacts = {}   # key = contact name, value = phone number


def is_valid_number(number):
    """Return True if the number has exactly 10 digits."""
    return number.isdigit() and len(number) == 10


def add_contact():
    """Add a new contact if the name is not already saved."""
    name = input("Enter name: ").strip().title()
    if name in contacts:
        print("Contact already exists. Use Update to change the number.")
        return
    number = input("Enter 10-digit phone number: ").strip()
    if not is_valid_number(number):
        print("Invalid number. It must have exactly 10 digits.")
        return
    contacts[name] = number
    print(f"Contact '{name}' added.")


def search_contact():
    """Search for a contact by name and show the number."""
    name = input("Enter name to search: ").strip().title()
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:
        print("Contact not found.")


def update_contact():
    """Change the number of an existing contact."""
    name = input("Enter name to update: ").strip().title()
    if name not in contacts:
        print("Contact not found.")
        return
    number = input("Enter new 10-digit phone number: ").strip()
    if not is_valid_number(number):
        print("Invalid number. It must have exactly 10 digits.")
        return
    contacts[name] = number
    print(f"Number updated for '{name}'.")


def delete_contact():
    """Remove a contact from the phone book."""
    name = input("Enter name to delete: ").strip().title()
    if name in contacts:
        del contacts[name]
        print(f"Contact '{name}' deleted.")
    else:
        print("Contact not found.")


def view_contacts():
    """Print all saved contacts in alphabetical order."""
    if not contacts:
        print("Phone book is empty.")
        return
    for name in sorted(contacts):
        print(f"{name:<12} {contacts[name]}")


def show_menu():
    """Print the menu options."""
    print("\n===== PHONE BOOK =====")
    print("1. Add contact")
    print("2. Search contact")
    print("3. Update number")
    print("4. Delete contact")
    print("5. View all contacts")
    print("6. Exit")


def main():
    """Repeat the menu until the user chooses Exit."""
    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()
        if choice == "1":
            add_contact()
        elif choice == "2":
            search_contact()
        elif choice == "3":
            update_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            view_contacts()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


main()
