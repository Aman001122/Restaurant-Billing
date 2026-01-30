from data import menu

def update_inventory(order):
    for i, qty in order.items():
        menu[i]["stock"] -= qty
