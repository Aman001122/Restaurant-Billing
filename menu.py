from data import menu

def view_menu():
    print("\n+----+---------------+--------+-------+")
    print("| ID | Item Name     | Price  | Stock |")
    print("+----+---------------+--------+-------+")
    for item_id, item in menu.items():
        print(f"| {item_id:<2} | {item['name']:<13} | ₹{item['price']:<5} | {item['stock']:<5} |")
    print("+----+---------------+--------+-------+")

def add_item():
    item_id = max(menu.keys()) + 1
    name = input("Item name: ")
    price = int(input("Price: "))
    stock = int(input("Stock: "))
    menu[item_id] = {"name": name, "price": price, "stock": stock}
    print("\nItem Added Successfully")
