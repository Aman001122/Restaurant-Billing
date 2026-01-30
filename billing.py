from data import menu

GST = 0.05
SERVICE_CHARGE = 0.10

def generate_bill(order):
    subtotal = 0

    print("\n+------------------------+----------+--------+")
    print("| Item Name              | Quantity | Amount |")
    print("+------------------------+----------+--------+")
    for i, qty in order.items():
        amount = menu[i]["price"] * qty
        subtotal += amount
        print(f"| {menu[i]['name']:<22} | {qty:<8} | ₹{amount:<5} |")

    gst = subtotal * GST
    service = subtotal * SERVICE_CHARGE
    total = subtotal + gst + service

    print("+------------------------+----------+--------+")
    print(f"| Subtotal               |          | ₹{subtotal:<5.2f} |")
    print(f"| GST (5%)               |          | ₹{gst:<5.2f} |")
    print(f"| Service Charge (10%)   |          | ₹{service:<5.2f} |")
    print(f"| TOTAL                  |          | ₹{total:<5.2f} |")
    print("+------------------------+----------+--------+")

    return total
