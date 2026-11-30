#there is the manu
menu = {
    "Chaai": 10,
    "Coffee": 20,
    "Cold Coffee": 30,
    "Lassi": 40,
    "Chocolate milkshake": 60,
    "Vanilla milkshake": 60,
    "Strawberry milkshake": 60,
    "Mango milkshake": 60,
    "Patty": 40,
    "Veg Sandwich": 50,
    "Chicken Sandwich": 60,
    "Veg Burger": 70,
    "Chicken Burger": 80,
}

#greeting the user
print("Welcome to Ado's PY Cafe cafe 🤗")
print("Here is the today's menu:\n Chaai: 10/-\n Coffee: 20/-\n Cold Coffee: 30/-\n Lassi: 40/-\n Chocolate milkshake: 60/-\n Vanilla milkshake: 60/-\n Strawberry milkshake: 60/-\n Mango milkshake: 60/-\n Patty: 40/-\n Veg Sandwich: 50/-\n Chicken Sandwich: 60/-\n Veg Burger: 70/-\n Chicken Burger: 80/-")

order_total = 0

item_1 = input("Please enter the first item you would like to order: ")
if item_1 in menu:
    order_total += menu[item_1]
    print( f"{item_1} has been added to your order. {order_total}")
else: 
    print(f"Sorry, {item_1} is not on the menu.")

another_item = input("Would you like to order another item? (yes/no): ")
if another_item == "yes":
    item_2 = input("Please enter the second item you would like to order: ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"{item_2} has been added to your order. Your current total is: {order_total}")
    else:
        print(f"Sorry, {item_2} is not on the menu.") 

else:
    print(f"Your final total is: {order_total}. Thank you for your order!")