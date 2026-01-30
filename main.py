from menu import show_menu
from order import take_order
from billing import generate_bill
from inventory import update_inventory
from sales import update_sales, show_sales

def payment():
    print("\nSelect Payment Method:")
    print("1. UPI")
    print("2. Credit Card")
    print("3. Net Banking")
    choice = input("Enter choice: ")

    if choice in ["1", "2", "3"]:
        print("\nThank you for the payment. Please come again! 🙏")
    else:
        print("Invalid payment option")

while True:
    print("\n1. View Menu")
    print("2. Take Order")
    print("3. View Sales")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        show_menu()

    elif choice == "2":
        show_menu()
        order = take_order()
        if order:
            total = generate_bill(order)
            update_inventory(order)
            update_sales(order, total)
            payment()

    elif choice == "3":
        show_sales()

    elif choice == "4":
        print("System Closed")
        break

    else:
        print("Invalid choice")
