from data import menu

def take_order():
    order = {}

    while True:
        item_input = input("Enter item ID (0 to finish): ").strip()

        if item_input == "" or item_input == "0":
            break

        if not item_input.isdigit():
            print("Please enter a valid number")
            continue

        item_id = int(item_input)

        if item_id not in menu:
            print("Invalid item ID")
            continue

        qty_input = input("Quantity: ").strip()

        if not qty_input.isdigit():
            print("Invalid quantity")
            continue

        qty = int(qty_input)

        if qty > menu[item_id]["stock"]:
            print("Insufficient stock")
            continue

        order[item_id] = order.get(item_id, 0) + qty

    if order:
        print("\n+----+---------------+----------+")
        print("| ID | Item Name     | Quantity |")
        print("+----+---------------+----------+")
        for item_id, qty in order.items():
            print(f"| {item_id:<2} | {menu[item_id]['name']:<13} | {qty:<8} |")
        print("+----+---------------+----------+")

    return order
