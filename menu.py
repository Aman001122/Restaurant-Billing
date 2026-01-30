from data import menu

def show_menu():
    print("\n+----+------------------------+--------+-------+")
    print("| ID | Item Name              | Price  | Stock |")
    print("+----+------------------------+--------+-------+")
    for i, item in menu.items():
        print(f"| {i:<2} | {item['name']:<22} | ₹{item['price']:<5} | {item['stock']:<5} |")
    print("+----+------------------------+--------+-------+")
