from menu import view_menu, add_item
from order import take_order
from billing import generate_bill
from inventory import update_inventory
from sales import update_sales, show_sales

while True:
    print("\n1. View Menu")
    print("2. Add Item")
    print("3. Take Order")
    print("4. View Daily Sales")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        view_menu()

    elif choice == "2":
        add_item()

    elif choice == "3":
        view_menu()
        order = take_order()
        if order:
            total = generate_bill(order)
            update_inventory(order)
            update_sales(order, total)
            print("Order completed successfully")

    elif choice == "4":
        show_sales()

    elif choice == "5":
        print("System Closed")
        break

    else:
        print("Invalid choice")
