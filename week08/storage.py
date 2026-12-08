from pathlib import Path
from cafe import MenuItem, CATEGORIES

DATA = Path(__file__).resolve().parent / "data"
MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"


def load_menu():
    menu = {}
    with open(MENU_FILE, "r", encoding="utf-8") as f:
        for line_num, raw_line in enumerate(f, start=1):
            line = raw_line.strip()
            if not line:
                continue

            parts = line.split("|")
            if len(parts) != 5:
                print(f"Skipped line {line_num}: {line}")
                continue

            code, name, category, price_str, stock_str = [p.strip() for p in parts]
            code = code.upper()
            category = category.lower()

            if category not in CATEGORIES:
                print(f"Skipped line {line_num}: {line}")
                continue

            try:
                price = float(price_str)
                stock = int(stock_str)
            except ValueError:
                print(f"Skipped line {line_num}: {line}")
                continue

            menu[code] = MenuItem(code, name, category, price, stock)
    return menu


def save_menu(menu):
    DATA.mkdir(parents=True, exist_ok=True)
    with open(MENU_FILE, "w", encoding="utf-8") as f:
        for item in menu.values():
            f.write(item.to_line() + "\n")


def append_order(order):
    DATA.mkdir(parents=True, exist_ok=True)
    with open(ORDERS_FILE, "a", encoding="utf-8") as f:
        f.write(order.to_line() + "\n")


def load_orders():
    if not ORDERS_FILE.exists():
        return []

    orders = []
    with open(ORDERS_FILE, "r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line:
                continue

            parts = line.split("|")
            if len(parts) != 4:
                continue

            order_id = int(parts[0])
            customer = parts[1]
            items_part = parts[2]
            total = float(parts[3])

            items = {}
            if items_part:
                for pair in items_part.split(","):
                    code, qty = pair.split(":")
                    items[code.upper()] = int(qty)

            orders.append((order_id, customer, items, total))
    return orders


def write_report(lines):
    DATA.mkdir(parents=True, exist_ok=True)
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
