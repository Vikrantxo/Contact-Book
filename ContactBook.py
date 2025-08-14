phonebook = []


def add_contact():
    new = {
        "Name": input("NAME : "),
        "Phone": int(input("PHONE : ")),
        "email": input("E-mail : "),
    }
    phonebook.append(new)


def view_contact():
    for i in phonebook:
        print(f'Name -> {i["Name"]} \n Phone -> {i["Phone"]} \n E-mail -> {i["email"]}')
        print("\n")


def search_contact():
    key = input("Enter the name you want to search: ").lower()
    found_match = False  # Use a flag to track if we find anything
    for contact in phonebook:
        # Make both the key and the contact's name lowercase for comparison
        if key in contact["Name"].lower():
            # Print the entire contact, not just the name, for more useful results
            print(contact)
            found_match = True

    # After the loop, if no matches were found, tell the user.
    if not found_match:
        print("No contact found matching your search.")


def delete_contact():
    key = input("Enter the name of the contact you want to delete: ")

    contact_to_delete = None
    found_contact = False

    for contact in phonebook:
        if contact["Name"].lower() == key.lower():
            contact_to_delete = contact
            found_contact = True
            break

    if found_contact:
        phonebook.remove(contact_to_delete)
        print(f"'{contact_to_delete['Name']}' has been deleted successfully.")
    else:
        print("Contact not found.")


def main():
    while True:
        try:
            print("\n" + "=" * 50)
            print("📱 CONTACT BOOK MANAGEMENT SYSTEM")
            print("=" * 50)
            print("1. Add Contact")
            print("2. View All Contacts")
            print("3. Search Contact")
            print("4. Delete Contact")
            print("5. Exit")
            print("=" * 50)

            choice = input("Enter your choice (1-5): ").strip()

            if choice == "1":
                add_contact()
            elif choice == "2":
                view_contact()
            elif choice == "3":
                search_contact()
            elif choice == "4":
                delete_contact()
            elif choice == "5":
                print("👋 Thank you for using Contact Book! Goodbye!")
                break
            else:
                print("❌ Invalid choice! Please enter 1, 2, 3, 4, or 5.")
        except ValueError:
            print("❌ Please enter a valid number!")
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break


# Run the application
if __name__ == "__main__":
    main()
