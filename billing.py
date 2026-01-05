from data import menu

GST = 0.05
SERVICE_CHARGE = 0.10

def generate_bill(order):
    subtotal = 0

    print("\n+---------------+----------+--------+")
    print("| Item Name     | Quantity | Amount |")
    print("+---------------+----------+--------+")

    for item_id, qty in order.items():
        amount = menu[item_id]["price"] * qty
        subtotal += amount
        print(f"| {menu[item_id]['name']:<13} | {qty:<8} | ₹{amount:<5} |")

    gst_amt = subtotal * GST
    service_amt = subtotal * SERVICE_CHARGE
    total = subtotal + gst_amt + service_amt

    print("+---------------+----------+--------+")
    print(f"| Subtotal      |          | ₹{subtotal:<5} |")
    print(f"| GST (5%)      |          | ₹{gst_amt:<5.2f} |")
    print(f"| Service (10%) |          | ₹{service_amt:<5.2f} |")
    print(f"| TOTAL         |          | ₹{total:<5.2f} |")
    print("+---------------+----------+--------+")

    return total
