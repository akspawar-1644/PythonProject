menu = {
    "pizza": 40,
    "pasta": 50,
    "burger": 60,
    "salad": 70,
    "coffee": 80,
}

print("Welcome to Python Restaurant!")

print("""
Pizza  : Rs 40
Pasta  : Rs 50
Burger : Rs 60
Salad  : Rs 70
Coffee : Rs 80
""")

orderTotal = 0

item1 = input("Enter the name of the item you want to order: ").lower()

if item1 in menu:
    orderTotal += menu[item1]
    print(f"Your item '{item1}' is added. Total bill = Rs {orderTotal}")
else:
    print(f"Sorry, we don't have '{item1}' in our menu.")

# Ask for another item regardless of whether first item exists
anotherItem = input("Do you want to order another item? (yes/no): ").lower()

if anotherItem == "yes":
    item2 = input("Enter the name of the second item: ").lower()

    if item2 in menu:
        orderTotal += menu[item2]
        print(f"Your item '{item2}' is added. Total bill = Rs {orderTotal}")
    else:
        print(f"Sorry, we don't have '{item2}' in our menu.")

print(f"\nYour final bill is Rs {orderTotal}")