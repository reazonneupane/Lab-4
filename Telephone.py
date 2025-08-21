import os

CONTACTS_FILE = "contacts.txt"

def add_contact(name, phone):
    try:
        with open(CONTACTS_FILE, "a") as f:
            f.write(f"{name},{phone}\n")
        print("Contact added successfully.")
    except Exception as e:
        print(f" Error: {e}")

def view_contacts():
    try:
        with open(CONTACTS_FILE, "r") as f:
            contacts = f.readlines()
        if not contacts:
            print(" No contacts found.")
        else:
            print("\n--- Contact List ---")
            for contact in contacts:
                name, phone = contact.strip().split(",")
                print(f"Name: {name}, Phone: {phone}")
    except FileNotFoundError:
        print(" Contact file not found.")
    except Exception as e:
        print(f"Error: {e}")

def search_contact(keyword):
    try:
        with open(CONTACTS_FILE, "r") as f:
            contacts = f.readlines()
        results = [c for c in contacts if keyword.lower() in c.lower()]
        if results:
            print("\n--- Search Results ---")
            for contact in results:
                name, phone = contact.strip().split(",")
                print(f"Name: {name}, Phone: {phone}")
        else:
            print("No contact found.")
    except FileNotFoundError:
        print("Contact file not found.")

def menu():
    while True:
        print("\ Contact Book Menu")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            add_contact(name, phone)
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            keyword = input("Enter name or phone to search: ")
            search_contact(keyword)
        elif choice == "4":
            print(" Exiting Contact Book.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    menu()
