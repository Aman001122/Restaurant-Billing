from data import menu

def update_inventory(order):
    for item_id, qty in order.items():
        menu[item_id]["stock"] -= qty
