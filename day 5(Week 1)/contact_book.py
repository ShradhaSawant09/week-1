
# -----------------------------------------
# PROJECT 5: CONTACT BOOK APPLICATION
# -----------------------------------------

# Create an empty dictionary to store contacts
contacts = {}


# Create a function to add a contact
def add_contact():

    # Ask the user for contact name
    name = input("Enter contact name: ").strip()

    # Ask the user for phone number
    phone = input("Enter phone number: ").strip()

    # Check that the name and phone are not empty
    if not name or not phone:
        print("Name and phone number cannot be empty!")
        return

    # Store the contact in the dictionary
    contacts[name] = phone

    print("Contact added successfully!")


# Create a function to search for a contact
def search_contact():

    # Ask which contact the user wants to search
    name = input("Enter name to search: ").strip()

    # Search using dictionary get()
    phone = contacts.get(name)

    # Check whether contact exists
    if phone is not None:

        print("Contact Found!")
        print("Name:", name)
        print("Phone:", phone)

    else:

        print("Contact not found!")


# Create a function to delete a contact
def delete_contact():

    # Ask which contact to delete
    name = input("Enter name to delete: ").strip()

    # Check whether contact exists
    if name in contacts:

        # Delete the contact
        del contacts[name]

        print("Contact deleted successfully!")

    else:

        print("Contact not found!")


# Create a function to display all contacts
def list_contacts():

    print("\n===== ALL CONTACTS =====")

    # Check whether dictionary is empty
    if not contacts:

        print("No contacts available.")

    else:

        # Display every contact
        for name, phone in contacts.items():

            print("Name:", name, "| Phone:", phone)


# Main menu of the application
while True:

    print("\n========================")
    print("      CONTACT BOOK")
    print("========================")

    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. List All Contacts")
    print("5. Exit")

    # Ask the user to select an option
    choice = input("Enter your choice (1-5): ").strip()


    # Check the user's choice

    if choice == "1":

        add_contact()

    elif choice == "2":

        search_contact()

    elif choice == "3":

        delete_contact()

    elif choice == "4":

        list_contacts()

    elif choice == "5":

        print("Thank you for using Contact Book!")

        # Stop the while loop
        break

    else:

        print("Invalid choice! Please select between 1 and 5.")
