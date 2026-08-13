import json
import os

FILENAME = "inventory.json"

inventory = [] # Starting with an empty inventory list 


# FILE HANDLING 

def load_inventory():
    global inventory

    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            inventory = json.load(file)
    else:
        inventory = []


def save_inventory():
    with open(FILENAME, "w") as file:
        json.dump(inventory, file, indent=4)


# Add Product function

def add_product():
    print("\n--- Add Product ---") # Displaying title of choice

    product_id = input("Enter Product ID: ").strip().upper() # Asking user to enter a product ID and storing it in variable 'product_id' 

        # Check for duplicate IDs
    for product in inventory:

            if product["id"] == product_id:

                  print("Error: Product ID already exists.")
            return

    product_name = input("Enter Product Name: ").strip() # Asking user to input Product name and storing it in 'product_name' variable 

    if product_name == "": #Checks if users have tried to enter a blank product name
        print("Product name cannot be empty.") # Displays error message to inform user
        return

    try:
        quantity = int(input("Enter Quantity: ")) # Asking user to input stock quantity and storing it as an integer in 'quantity' variable 

        if quantity < 0: # Checking if quanitity entered is greater than 0
            print("Quantity cannot be negative.") # Displays this error message of user has entered a negative number
            return

    except ValueError:
        print("Please enter a valid number.") # Displays error message if user doesn't enter a valid number 
        return

    product = { # If user inputs correct information, it stores the inputs under the correct variables 
        "id": product_id,
        "name": product_name,
        "quantity": quantity
    }

    inventory.append(product) # adds the product details to the inventory 

    print("Product added successfully.") # displays success message to user to inform them the product was added 


def view_products(): # View product function 
    print("\n--- Inventory List ---") # Title for inventory list displayed to customer 

    if len(inventory) == 0: # If no items in inventory 
        print("No products found.") # displays this message to let user know there are no products
        return

    for product in inventory: # Goes through each product in the inventory 
        print( # Displays each ID, Name and Quantity related to each product 
            f"ID: {product['id']} | "
            f"Name: {product['name']} | "
            f"Quantity: {product['quantity']}"
        )


def search_product(): # Search product function 
    print("\n--- Search Product ---") # Displays search product title for user 

    search_id = input("Enter Product ID: ").strip() # ask user to input the product ID they'd like to search, and stores it in 'search_id' variable 

    for product in inventory: # for each product in the inventory list
        if product["id"].lower() == search_id.lower(): # it checks each product id, until product id matches the id the users entered
            print("\nProduct Found:") # if found, displays this success message to user
            print( # then outputs the products id, name and quantity
                f"ID: {product['id']} | "
                f"Name: {product['name']} | "
                f"Quantity: {product['quantity']}"
            )
            return

    print("Product not found.") # if no id matches, it displays this message to inform user


def update_stock(): # Update stock function
    print("\n--- Update Stock ---") # displays update stock to inform user

    update_id = input("Enter Product ID: ").strip() # ask the user to input product id and stores it under 'update_id' variable

    for product in inventory: # checks for each product in the inventory

        if product["id"].lower() == update_id.lower(): # it checks each product id, until product id matches the id the users entered

            try:
                new_quantity = int(
                    input("Enter New Quantity: ") # ask user to enter new quantity as an integer and stores it under 'new_quantity' variable
                )

                if new_quantity < 0: # new quantity entered is lower than 0
                    print("Quantity cannot be negative.") # displays this error message to inform user
                    return

                product["quantity"] = new_quantity # Updates product qauntity to the new quantity entered by user

                print("Stock updated successfully.") # displays success message to user once completed

                return

            except ValueError: # checks if user enters incorrect value
                print("Please enter a valid number.") # displays this error message if users enter invalid number 
                return

    print("Product not found.") # displays product not found if user enters invalid product id 


def delete_product(): # delete product function
    print("\n--- Delete Product ---") # displaying delete product title for user

    delete_id = input("Enter Product ID: ").strip() # asking user to input product ID and storing it under 'delete_id' variable

    for product in inventory: # checks products in inventory 

        if product["id"].lower() == delete_id.lower(): # it checks each product id, until product id matches the id the users entered

            inventory.remove(product) # removes product from the inventory 

            print("Product deleted successfully.") # displays error message to confirm successful deleted 

            return

    print("Product not found.") # displays error message if user enters incorrect product id 


def low_stock_report(): # low stock report function
    print("\n--- Low Stock Report ---") # displaying low stock report title for user

    found = False # setting variable 'found' to be false 

    for product in inventory: # checks products in inventory 

        if product["quantity"] < 10: # checks if quantity of a product is less than 10 

            print( # if it is less than 10, it displays the products id, name and quantity 
                f"ID: {product['id']} | "
                f"Name: {product['name']} | "
                f"Quantity: {product['quantity']}"
            )

            found = True # sets 'found' to be true once product found 

    if not found: # if there are no low stock products, so nothing has been found
        print("No low-stock products.") # displays this message to inform the user 


# Main Menu function

def display_menu():
    print("\n" + "=" * 40)
    print(" STOCK INVENTORY MANAGEMENT SYSTEM") # Title of the system 
    print("=" * 40)

    print("1. Add Product") # choice 1 add product 
    print("2. View Products") # choice 2 view product
    print("3. Search Product") # choice 3 search product 
    print("4. Update Stock") # choice 4 update stock
    print("5. Delete Product") # choice 5 delete product
    print("6. Low Stock Report") #choice 6 low stock report 
    print("7. Exit") # choice 7 exit system


# ---------- MAIN PROGRAM ----------

def main(): # main function

    load_inventory() 

    while True:

        display_menu() # displays the menu from menu function 

        choice = input("\nEnter your choice: ") # ask user to enter their choice 

        if choice == "1":
            add_product() # if they input 1, run the add_product function 

        elif choice == "2":
            view_products() #  if they input 2, run the view_products function 

        elif choice == "3":
            search_product() # if they input 3, run the search_product function 

        elif choice == "4":
            update_stock() # if they input 4, run the update stock function 

        elif choice == "5":
            delete_product() # if they input 5, run the delete product function

        elif choice == "6":
            low_stock_report() # if they input 6, run the low stock report function 

        elif choice == "7":

            save_inventory() # if they pick 7, save the current inventory 

            print("Inventory saved.") # display message to user to let them know the inventory has been saved
            print("Program closed.") # display message to let user know the program has ended 

            break

        else:
            print("Invalid choice. Please try again.") # displays error message if user enters incorrect choice 


main() 