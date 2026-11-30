inventory = {
    "P101": {"name": "Mouse", "price": 25.0, "stock": 10},
    "P102": {"name": "Keyboard", "price": 75.0, "stock": 5},
    "P103": {"name": "USB Hub", "price": 30.0, "stock": 2},
}
total_revenue = 0.0


def show_stock():
    for code, item in inventory.items():
        print(f"{code} | {item['name']} | ${item['price']:.2f} | Stock: {item['stock']}")


def sell_item():
    global total_revenue
    code = input("Product code: ").strip().upper()
    if code not in inventory:
        print("Product not found.")
        return

    qty = int(input("Quantity: "))
    if qty <= 0 or qty > inventory[code]["stock"]:
        print("Invalid or insufficient stock.")
        return

    inventory[code]["stock"] -= qty
    total_revenue += qty * inventory[code]["price"]
    print(f"Sold {qty} x {inventory[code]['name']}.")


def restock_item():
    code = input("Product code: ").strip().upper()
    if code in inventory:
        qty = int(input("Quantity to add: "))
        if qty > 0:
            inventory[code]["stock"] += qty
            print(f"Updated stock: {inventory[code]['stock']}")
    else:
        name = input("New product name: ").strip()
        price = float(input("Price: "))
        qty = int(input("Initial stock: "))
        inventory[code] = {"name": name, "price": price, "stock": qty}
        print(f"Added {name}.")


def print_report():
    total_value = sum(i["price"] * i["stock"] for i in inventory.values())
    low_stock = [c for c, i in inventory.items() if i["stock"] <= 3]
    print(f"Products: {len(inventory)} | Inventory Value: ${total_value:.2f}")
    print(f"Total Sales Revenue: ${total_revenue:.2f} | Low Stock: {low_stock}")


while True:
    cmd = input("\nCommand (show / sell / restock / report / exit): ").strip().lower()
    if cmd == "show":
        show_stock()
    elif cmd == "sell":
        sell_item()
    elif cmd == "restock":
        restock_item()
    elif cmd == "report":
        print_report()
    elif cmd == "exit":
        break
    else:
        print("Unknown command.")
