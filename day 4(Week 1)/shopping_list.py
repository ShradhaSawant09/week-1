
# Practice 6: Shopping List with a Menu
# Features: Add item, Remove item, View list and Quit


# STEP 1: Create an empty shopping list

shopping_list = []


# STEP 2: Create a menu using while loop

# while True keeps the menu running continuously.
# The menu stops only when the user selects Quit.

while True:

    print("\n===== SHOPPING LIST MENU =====")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. View Shopping List")
    print("4. Quit")

    # input() takes the user's choice.
    # input() always returns the entered value as a string.

    choice = input("\nChoose an option (1-4): ")


    # STEP 3: Add an item

    if choice == "1":

        # Ask the user which item they want to add.
        # strip() removes unnecessary spaces from the beginning and end.

        item = input("Enter item to add: ").strip()

        # Check whether the user entered something.
        # Empty input should not be added to the list.

        if item:

            # append() adds the new item at the end of the list.

            shopping_list.append(item)

            print(f"'{item}' has been added to your shopping list.")

        else:

            print("You didn't enter an item. Please try again.")


    # STEP 4: Remove an item

    elif choice == "2":

        # Ask the user which item they want to remove.

        item = input("Enter item to remove: ").strip()

        # Check whether the item exists in the shopping list.
        # 'in' checks whether a value is present in a list.

        if item in shopping_list:

            # remove() deletes the first matching item from the list.

            shopping_list.remove(item)

            print(f"'{item}' has been removed from your shopping list.")

        else:

            print("Sorry, this item is not in your shopping list.")


    # STEP 5: View the shopping list

    elif choice == "3":

        # len() counts how many items are in the list.
        # If the length is zero, the list is empty.

        if len(shopping_list) == 0:

            print("Your shopping list is empty.")

        else:

            print("\n===== YOUR SHOPPING LIST =====")

            # enumerate() gives each item a number.
            # start=1 makes numbering begin from 1 instead of 0.

            for number, item in enumerate(shopping_list, start=1):

                print(f"{number}. {item}")


    # STEP 6: Quit the program

    elif choice == "4":

        print("Thank you for using the Shopping List Program!")
        print("Goodbye!")

        # break stops the while loop.
        # This ends the program.

        break


    # STEP 7: Handle invalid choices

    else:

        print("Invalid choice!")
        print("Please enter 1, 2, 3 or 4.")
