class ItemToPurchase:
    def __init__(self, name="none", price=0.0, quantity=0,
                 description="none"):  # constructor with default values
        self.name = name  # item name
        self.price = price  # item price
        self.quantity = quantity  # item quantity
        self.description = description  # item description

    def print_item_cost(self):
        # display the item name, quantity, and total cost of the item
        total_cost = self.price * self.quantity  # cost of this item
        # show the price and the item total with two decimal places
        print(f"{self.name} {self.quantity} @ ${self.price:.2f} = "
              f"${total_cost:.2f}")

    def print_item_description(self):
        # display the item name and description on one line
        print(f"{self.name}: {self.description}")


class ShoppingCart:
    def __init__(self, customer_name="none",
                 current_date="January 1, 2020"):  # default values
        self.customer_name = customer_name  # customer name
        self.current_date = current_date  # current date as a string
        self.cart_items = []  # list to store the ItemToPurchase objects

    def add_item(self, item):  # add an ItemToPurchase object to the cart
        self.cart_items.append(item)  # add the item to the end of the list

    def remove_item(self, item_name):  # remove an item by name
        for item in self.cart_items:  # loop through each item in the cart
            # the match is case-sensitive
            if item.name == item_name:
                self.cart_items.remove(item)  # remove the item
                return  # exit after removing the item
        # the loop finished without a match
        print("Item not found in cart. Nothing removed.")

    def modify_item(self, item):  # update an item already in the cart
        for cart_item in self.cart_items:  # loop through each item
            if cart_item.name == item.name:  # condition if the name matches
                # update only the values that were provided, since "none",
                # 0.0, and 0 are the defaults
                if item.description != "none":
                    cart_item.description = item.description
                if item.price != 0.0:
                    cart_item.price = item.price
                if item.quantity != 0:
                    cart_item.quantity = item.quantity
                return  # exit after modifying the item
        # the loop finished without a match
        print("Item not found in cart. Nothing modified.")

    def get_num_items(self):  # return the total quantity of all items
        total_quantity = 0  # initialize the total quantity
        for item in self.cart_items:  # loop through each item in the cart
            total_quantity = total_quantity + item.quantity  # add quantity
        return total_quantity  # total quantity of all items

    def get_cost_of_cart(self):  # return the total cost of all items
        total_cost = 0.0  # initialize the total cost
        for item in self.cart_items:  # loop through each item in the cart
            # add the cost of this item
            total_cost = total_cost + (item.price * item.quantity)
        return total_cost  # total cost of all items

    def print_total(self):  # display the full cart or the empty message
        print("OUTPUT SHOPPING CART")  # display the heading
        print(f"{self.customer_name}'s Shopping Cart - "
              f"{self.current_date}")  # customer name and date
        print(f"Number of Items: {self.get_num_items()}")  # total quantity
        if len(self.cart_items) == 0:  # condition if the cart has no items
            print("SHOPPING CART IS EMPTY")  # empty cart message
        else:
            for item in self.cart_items:  # loop through each item
                item.print_item_cost()  # name, quantity, and cost of item
        # display the total cost of the cart with two decimal places
        print(f"Total: ${self.get_cost_of_cart():.2f}")

    def print_descriptions(self):  # display the description of every item
        print("OUTPUT ITEMS' DESCRIPTIONS")  # display the heading
        print(f"{self.customer_name}'s Shopping Cart - "
              f"{self.current_date}")  # customer name and date
        print("Item Descriptions")  # display the subheading
        for item in self.cart_items:  # loop through each item in the cart
            item.print_item_description()  # name and description of item


def print_menu(cart):  # interact with the cart until the user quits
    menu = (
        "\nMENU\n"
        "a - Add item to cart\n"
        "r - Remove item from cart\n"
        "c - Change item quantity\n"
        "i - Output items' descriptions\n"
        "o - Output shopping cart\n"
        "q - Quit"
    )  # text of the menu options
    choice = ""  # initialize the menu choice
    while choice != "q":  # keep looping until the user selects q
        print(menu)  # display the menu each time
        # strip and lower so that " A " and "a" are both accepted
        choice = input("Choose an option:\n").strip().lower()
        if choice == "a":  # condition to add an item
            item = ItemToPurchase()  # create a new item object
            item.name = input("Enter the item name:\n").strip()
            item.description = input("Enter the item description:\n").strip()
            try:  # catch an invalid number and return to the menu
                item.price = float(input("Enter the item price:\n").strip())
                item.quantity = int(
                    input("Enter the item quantity:\n").strip())
                # a blank name, negative price, or quantity below 1 is invalid
                if item.name == "" or item.price < 0 or item.quantity < 1:
                    print("Invalid item. Item not added.")
                else:
                    cart.add_item(item)  # add only after everything is valid
            except ValueError:  # price or quantity is not a valid number
                print("Invalid number. Item not added.")
        elif choice == "r":  # condition to remove an item
            cart.remove_item(
                input("Enter the name of the item to remove:\n").strip())
        elif choice == "c":  # condition to change the quantity of an item
            item = ItemToPurchase()  # temporary object for the new quantity
            item.name = input("Enter the item name:\n").strip()
            try:  # catch an invalid number and return to the menu
                # the other values stay at their defaults
                item.quantity = int(
                    input("Enter the new quantity:\n").strip())
                # quantity 0 would be ignored by modify_item (assumption)
                if item.quantity < 1:
                    print("Quantity must be 1 or more. "
                          "Use r to remove an item. Quantity not changed.")
                else:
                    cart.modify_item(item)  # update the matching item
            except ValueError:  # quantity is not a valid number
                print("Invalid number. Quantity not changed.")
        elif choice == "i":  # condition to display the descriptions
            cart.print_descriptions()
        elif choice == "o":  # condition to display the cart
            cart.print_total()
        elif choice != "q":  # any other entry, except q, is invalid
            print("Invalid option. Please choose a, r, c, i, o, or q.")


customer_name = input("Please type your name: ").strip()  # get the name

current_month = 0  # initialize the month so the loop starts
while current_month < 1 or current_month > 12:  # until the month is valid
    try:  # catch a month that is not a number
        current_month = int(input(
            "Please enter the current month from 1 to 12: ").strip())
        if current_month < 1 or current_month > 12:  # outside valid range
            print("Invalid month. Enter a month from 1 to 12.")
    except ValueError:  # the entry is not a whole number
        # the month keeps its invalid value, so the loop asks again
        print("Invalid month. Enter a number from 1 to 12.")

# days in each month, leap year is ignored for now
days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
last_day = days_in_month[current_month - 1]  # last valid day of the month

current_day = 0  # initialize the day so the loop starts
while current_day < 1 or current_day > last_day:  # until the day is valid
    try:  # catch a day that is not a number
        current_day = int(input(
            f"Please enter the current date from 1 to {last_day}: ").strip())
        if current_day < 1 or current_day > last_day:  # outside valid range
            print(f"Invalid date. Enter a date from 1 to {last_day}.")
    except ValueError:  # the entry is not a whole number
        # the day keeps its invalid value, so the loop asks again
        print(f"Invalid date. Enter a number from 1 to {last_day}.")

# the year starts at -1 because 0 is a valid year
current_year = -1
while current_year < 0 or current_year > 99:  # until the year is valid
    try:  # catch a year that is not a number
        current_year = int(input(
            "Please enter the current year from 00 to 99: ").strip())
        if current_year < 0 or current_year > 99:  # outside valid range
            print("Invalid year. Enter a year from 00 to 99.")
    except ValueError:  # the entry is not a whole number
        # the year keeps its invalid value, so the loop asks again
        print("Invalid year. Enter a number from 00 to 99.")

# month names used to convert the month number to a name
month_names = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November",
               "December"]
# the year is assumed to be 20xx because the prompt only collects two digits
date_string = (f"{month_names[current_month - 1]} {current_day}, "
               f"20{current_year:02d}")

print("Customer name is", customer_name)  # display the customer name
print("Today is", date_string)  # display the date

cart = ShoppingCart(customer_name, date_string)  # create the cart
print_menu(cart)  # start the menu