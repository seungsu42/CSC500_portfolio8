def get_number(prompt, low, high): #asks until the user enters a whole number between low and high.
    while True: #keep asking until the number is valid.
        try: #catch typing something that is not a number.
            number = int(input(prompt).strip()) #gets the number and removes extra spaces.
            if low <= number <= high: #condition if the number is in the valid range.
                return number #give back the valid number.
            print(f"Invalid number. Enter a number from {low} to {high}.") #the number was out of range.
        except ValueError: #the entry was not a whole number.
            print(f"Invalid entry. Enter a number from {low} to {high}.") #friendly error message.

class ItemToPurchase:
    def __init__(self, name="none", price=0.0, quantity=0, description="none"): #constructor with default values.
        self.name = name #item name.
        self.price = price #item price.
        self.quantity = quantity #item quantity.
        self.description = description #item description.

    def print_item_cost(self): #display the item name, quantity, and total cost of the item.
        total_cost = self.price * self.quantity #calculate the total cost of the item.
        print(f"{self.name} {self.quantity} @ ${self.price} = ${total_cost}") #same format as Milestone 6.

    def print_item_description(self): #display the item name and description.
        print(f"{self.name}: {self.description}") #display the name and description on one line.

class ShoppingCart:
    def __init__(self, customer_name="none", current_date="January 1, 2020"): #constructor with the default values.
        self.customer_name = customer_name #customer name.
        self.current_date = current_date #current date as a string.
        self.cart_items = [] #list to store the ItemToPurchase objects.

    def add_item(self, item): #add an ItemToPurchase object to the cart.
        self.cart_items.append(item) #add the item to the end of the list.

    def remove_item(self, item_name): #remove an item by name.
        for item in self.cart_items: #loop through each item in the cart.
            if item.name == item_name: #condition if the name matches. The match is case-sensitive.
                self.cart_items.remove(item) #remove the item from the cart.
                return #exit after removing the item.
        print("Item not found in cart. Nothing removed.") #the loop finished without a match.

    def modify_item(self, item): #update an item already in the cart.
        for cart_item in self.cart_items: #loop through each item in the cart.
            if cart_item.name == item.name: #condition if the name matches.
                if item.description != "none": #update only if a new description was provided.
                    cart_item.description = item.description #assign the new description.
                if item.price != 0.0: #update only if a new price was provided.
                    cart_item.price = item.price #assign the new price.
                if item.quantity != 0: #update only if a new quantity was provided.
                    cart_item.quantity = item.quantity #assign the new quantity.
                return #exit after modifying the item.
        print("Item not found in cart. Nothing modified.") #the loop finished without a match.

    def get_num_items(self): #return the total quantity of all items.
        total_quantity = 0 #initialize the total quantity.
        for item in self.cart_items: #loop through each item in the cart.
            total_quantity = total_quantity + item.quantity #add the quantity of this item.
        return total_quantity #return the total quantity of all items.

    def get_cost_of_cart(self): #return the total cost of all items.
        total_cost = 0.0 #initialize the total cost.
        for item in self.cart_items: #loop through each item in the cart.
            total_cost = total_cost + (item.price * item.quantity) #add the cost of this item.
        return total_cost #return the total cost of all items.

    def print_total(self): #display the full cart or the empty message.
        print("OUTPUT SHOPPING CART") #display the heading.
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}") #display the customer name and the date.
        print(f"Number of Items: {self.get_num_items()}") #display the total quantity of all items.
        if len(self.cart_items) == 0: #condition if the cart has no items.
            print("SHOPPING CART IS EMPTY") #display the empty cart message.
        else:
            for item in self.cart_items: #loop through each item in the cart.
                item.print_item_cost() #display the name, quantity, and cost of the item.
        print(f"Total: ${self.get_cost_of_cart()}") #display the total cost of the cart.

    def print_descriptions(self): #display the description of every item.
        print("OUTPUT ITEMS' DESCRIPTIONS") #display the heading.
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}") #display the customer name and the date.
        print("Item Descriptions") #display the subheading.
        for item in self.cart_items: #loop through each item in the cart.
            item.print_item_description() #display the name and description of the item.

def print_menu(cart): #interact with the cart until the user quits.
    menu = (
        "\nMENU\n"
        "a - Add item to cart\n"
        "r - Remove item from cart\n"
        "c - Change item quantity\n"
        "i - Output items' descriptions\n"
        "o - Output shopping cart\n"
        "q - Quit"
    ) #text of the menu options.
    choice = "" #initialize the menu choice.
    while choice != "q": #keep looping until the user selects q.
        print(menu) #display the menu each time.
        choice = input("Choose an option:\n").strip().lower() #so A and a are both accepted.
        if choice == "a": #condition to add an item.
            item = ItemToPurchase() #create a new object of the ItemToPurchase class.
            item.name = input("Enter the item name:\n").strip() #prompt for the item name.
            item.description = input("Enter the item description:\n").strip() #prompt for the item description.
            try: #catch an invalid number and return to the menu.
                item.price = float(input("Enter the item price:\n").strip()) #prompt for the item price.
                item.quantity = int(input("Enter the item quantity:\n").strip()) #prompt for the item quantity.
                if item.name == "" or item.price < 0 or item.quantity < 1: #blank name, negative price, or quantity below 1 makes no sense.
                    print("Invalid item. Item not added.") #display the error message.
                else:
                    cart.add_item(item) #add the item only after everything is valid.
            except ValueError: #condition if the price or quantity is not a valid number.
                print("Invalid number. Item not added.") #display the error message.
        elif choice == "r": #condition to remove an item.
            cart.remove_item(input("Enter the name of the item to remove:\n").strip()) #prompt for the name and remove it.
        elif choice == "c": #condition to change the quantity of an item.
            item = ItemToPurchase() #create a temporary object that holds only the new quantity.
            item.name = input("Enter the item name:\n").strip() #prompt for the name of the item to change.
            try: #catch an invalid number and return to the menu.
                item.quantity = int(input("Enter the new quantity:\n").strip()) #the other values stay at their defaults.
                if item.quantity < 1: #quantity 0 would be ignored by modify_item, so it is not allowed. This is my assumption.
                    print("Quantity must be 1 or more. Use r to remove an item. Quantity not changed.") #display the error message.
                else:
                    cart.modify_item(item) #update the matching item in the cart.
            except ValueError: #condition if the quantity is not a valid number.
                print("Invalid number. Quantity not changed.") #display the error message.
        elif choice == "i": #condition to display the descriptions.
            cart.print_descriptions() #display the description of every item.
        elif choice == "o": #condition to display the cart.
            cart.print_total() #display the full cart or the empty message.
        elif choice != "q": #any other entry is invalid, and q is excluded so the program can quit.
            print("Invalid option. Please choose a, r, c, i, o, or q.") #display the error message.

customer_name = input("Please type your name: ").strip() #prompt the user to enter their name.
current_month = get_number("Please enter the current month from 1 to 12: ", 1, 12) #prompt for a valid month.
days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31] #days in each month. Leap year is ignored for now.
current_day = get_number(f"Please enter the current date from 1 to {days_in_month[current_month - 1]}: ", 1, days_in_month[current_month - 1]) #prompt for a valid day for that month.
current_year = get_number("Please enter the current year from 00 to 99: ", 0, 99) #prompt for a valid two-digit year.

month_names = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"] #month names.
date_string = f"{month_names[current_month - 1]} {current_day}, 20{current_year:02d}" #the year is assumed to be 20xx.

print("Customer name is", customer_name) #display the customer name.
print("Today is", date_string) #display the date.

cart = ShoppingCart(customer_name, date_string) #create the cart.
print_menu(cart) #start the menu.
