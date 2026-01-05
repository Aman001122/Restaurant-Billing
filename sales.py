from data import daily_sales

def update_sales(order, total):
    daily_sales["total_revenue"] += total
    for item_id, qty in order.items():
        daily_sales["items_sold"][item_id] = daily_sales["items_sold"].get(item_id, 0) + qty

def show_sales():
    print("\n+----------------------+----------+")
    print("| Metric               | Value    |")
    print("+----------------------+----------+")
    print(f"| Total Revenue        | ₹{daily_sales['total_revenue']:<7.2f} |")
    print("+----------------------+----------+")

    print("\n+----------+----------+")
    print("| Item ID  | Quantity |")
    print("+----------+----------+")
    for item_id, qty in daily_sales["items_sold"].items():
        print(f"| {item_id:<8} | {qty:<8} |")
    print("+----------+----------+")
