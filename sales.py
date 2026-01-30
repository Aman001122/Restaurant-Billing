from data import daily_sales, menu

def update_sales(order, total):
    daily_sales["total_revenue"] += total
    for item_id, qty in order.items():
        daily_sales["items_sold"][item_id] = daily_sales["items_sold"].get(item_id, 0) + qty

def show_sales():
    print("\n+----+------------------------+----------+--------------+")
    print("| ID | Item Name              | Sold Qty | Total Amount |")
    print("+----+------------------------+----------+--------------+")

    for item_id, sold_qty in daily_sales["items_sold"].items():
        item_name = menu[item_id]["name"]
        price = menu[item_id]["price"]
        total_amount = price * sold_qty

        print(
            f"| {item_id:<2} | {item_name:<22} | {sold_qty:<8} | ₹{total_amount:<10.2f} |"
        )

    print("+----+------------------------+----------+--------------+")
    print(f"Total Revenue: ₹{daily_sales['total_revenue']:.2f}")
