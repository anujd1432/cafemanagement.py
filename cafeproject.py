##cafe management system
##define manu
# Cafe Management System

# Define menu
menu = {
    'pizza': 40,
    'pasta': 50,
    'burger': 70,
    'salad': 20,
    'coffee': 80,
}

# Greet
print("Welcome to our Restaurant!")
for item ,price in menu.items():
    print(f"{item} :rs{price}")

order_total = 0

while True:
    item_1 = input("\nEnter the name of the item you want to order: ").lower()

    if item_1 in menu:
        order_total += menu[item_1]
        print(f"Your item '{item_1.capitalize()}' has been added to your order.")
    else:
        print(f"Sorry, '{item_1}' is not available.")

    another_order = input("Do you want to add another item? (Yes or No): ").lower()
    if another_order != "yes":
        break

print(f"\nThe total amount to pay is: Rs {order_total}")

feedback = input("\nWas your experience good? (Yes or No): ").lower()

if feedback == "yes":
    feed=input("what did you like:")
    print("Thank you for your positive feedback!")
else:
    reason = input("What went wrong? Please tell us so we can improve: ")
    print("Thanks for your feedback! We will improve:", reason)
