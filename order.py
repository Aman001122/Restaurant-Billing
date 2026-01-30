from data import menu

def take_order():
    order = {}

    while True:
        item_input = input("Enter item ID (0 to finish): ").strip()
        if item_input == "" or item_input == "0":
            break

        if not item_input.isdigit() or int(item_input) not in menu:
            print("Invalid item ID")
            continue

        qty_input = input("Quantity: ").strip()
        if not qty_input.isdigit():
            print("Invalid quantity")
            continue

        qty = int(qty_input)
        if qty > menu[int(item_input)]["stock"]:
            print("Insufficient stock")
            continue

        order[int(item_input)] = order.get(int(item_input), 0) + qty

    if order:
        print("\nThank you for placing your order! 😊")

    return order
