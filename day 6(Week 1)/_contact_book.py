
# ==========================================
# PROJECT 6: CONTACT BOOK
# ==========================================


# Dictionary to store all contacts
contacts = {}


# Function 1: Add a contact
def add_contact():

    print("\n--- Add Contact ---")

    # Take contact information
    name = input("Enter contact name: ").strip()
    phone = input("Enter phone number: ").strip()

    # Check whether the name is empty
    if not name:
        print("Name cannot be empty.")
        return

    # Check whether the phone number contains only digits
    if not phone.isdigit():
        print("Please enter a valid phone number.")
        return

    # Store the contact
    contacts[name] = phone

    print("Contact added successfully!")


# Function 2: View all contacts
def view_contacts():

    print("\n--- All Contacts ---")

    # Check whether contacts are available
    if not contacts:

        print("No contacts available.")

        return

    # Display all contacts
    for name, phone in contacts.items():

        print("Name:", name, "| Phone:", phone)


# Function 3: Search for a contact
def search_contact():

    print("\n--- Search Contact ---")

    name = input("Enter the name to search: ").strip()

    # Check whether the contact exists
    if name in contacts:

        print("Contact found!")
        print("Name:", name)
        print("Phone:", contacts[name])

    else:

        print("Contact not found.")


# Function 4: Update a contact
def update_contact():

    print("\n--- Update Contact ---")

    name = input("Enter the contact name to update: ").strip()

    # Check whether contact exists
    if name in contacts:

        new_phone = input("Enter new phone number: ").strip()

        if not new_phone.isdigit():

            print("Please enter a valid phone number.")
            return

        # Update the phone number
        contacts[name] = new_phone

        print("Contact updated successfully!")

    else:

        print("Contact not found.")


# Function 5: Delete a contact
def delete_contact():

    print("\n--- Delete Contact ---")

    name = input("Enter the contact name to delete: ").strip()

    # Check whether contact exists
    if name in contacts:

        del contacts[name]

        print("Contact deleted successfully!")

    else:

        print("Contact not found.")


# Function 6: Main menu
def main():

    print("===== MY CONTACT BOOK =====")

    # Display menu repeatedly
    while True:

        print("\n1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        # Call the required function
        if choice == "1":

            add_contact()

        elif choice == "2":

            view_contacts()

        elif choice == "3":

            search_contact()

        elif choice == "4":

            update_contact()

        elif choice == "5":

            delete_contact()

        elif choice == "6":

            print("Thank you for using Contact Book!")
            break

        else:

            print("Invalid choice. Please try again.")


# Start the application
if __name__ == "__main__":
    main()
