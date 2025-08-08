# Cafe Management System

# Menu Items
menu = {
    "Food": {
        "Burger": 5.99,
        "Pizza": 8.49,
        "Pasta": 7.25
    },
    "Beverage": {
        "Coffee": 2.99,
        "Tea": 1.99,
        "Smoothie": 4.50
    },
    "Dessert": {
        "Ice Cream": 3.00,
        "Brownie": 2.50,
        "Cake": 3.75
    }
}

# Store customer order and bill
order_list = []
total_bill = 0.0

# Welcome Message
print("Welcome to The Food Park! 🍽️\n")

# Function to display menu
def display_menu():
    print("Here's our menu:")
    for category, items in menu.items():
        print(f"\n--- {category} ---")
        for item, price in items.items():
            print(f"{item}: ${price:.2f}")
    print("\n")

# Function to take order
def take_order():
    global total_bill
    while True:
        category = input("What would you like to order from? (Food/Beverage/Dessert): ").title()
        if category not in menu:
            print("Invalid category. Please choose from Food, Beverage, or Dessert.")
            continue

        print(f"\nAvailable {category}s:")
        for item in menu[category]:
            print(f"- {item}")

        item_choice = input(f"Enter the {category.lower()} item you want: ").title()
        if item_choice in menu[category]:
            price = menu[category][item_choice]
            order_list.append((item_choice, price))
            total_bill += price
            print(f"{item_choice} added to your order. ${price:.2f}\n")
        else:
            print("Item not found in that category.\n")
            continue

        more = input("Would you like to order something else? (yes/no): ").lower()
        if more != 'yes':
            break

# Function to print receipt
def print_receipt():
    print("\n----- Receipt -----")
    for item, price in order_list:
        print(f"{item}: ${price:.2f}")
    print("-------------------")
    print(f"Total Bill: ${total_bill:.2f}")
    print("Thank you for visiting The Food Park! 🍰\n")

# Main Program
display_menu()
take_order()
print_receipt()
