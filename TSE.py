import csv
import json
import random
import uuid
from datetime import datetime

# =========================
# DATA INITIALIZATION
# =========================

balance = 100000

market = {
    "GOLD": {"price": 200, "available": 1000},
    "OIL": {"price": 50, "available": 2000},
    "APPLE": {"price": 150, "available": 500},
    "TESLA": {"price": 300, "available": 300},
    "BITCOIN": {"price": 50000, "available": 50}
}

portfolio = {}
transactions = []

news = [
    "Oil supply increased.",
    "Tesla reports record profits.",
    "Bitcoin demand rises.",
    "Gold market weakens."
]

# =========================
# USER SYSTEM
# =========================

def strong_password(password):
    return (
        len(password) >= 8 and
        any(c.isupper() for c in password) and
        any(c.islower() for c in password) and
        any(c.isdigit() for c in password)
    )

def register_user():
    username = input("Username: ")
    password = input("Password: ")

    if not strong_password(password):
        print("Weak password! Must be 8+ chars with upper, lower, digit.")
        return

    with open("users.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([username, password, 100000])

    print("User registered successfully!")

# =========================
# MARKET FUNCTIONS
# =========================

def update_market():
    for asset in market:
        change = random.randint(-20, 20)
        market[asset]["price"] = max(1, market[asset]["price"] + change)

def view_market():
    print("\nMARKET")
    print("-" * 40)

    for asset, info in market.items():
        print(f"{asset:<10} Price: ${info['price']:<10} Available: {info['available']}")

    print("\nNEWS:", random.choice(news))

def search_asset():
    name = input("Asset name: ").upper()

    if name in market:
        print(f"{name} Price: ${market[name]['price']} Available: {market[name]['available']}")
    else:
        print("Asset not found.")

# =========================
# TRANSACTION SYSTEM
# =========================

def save_transaction(action, asset, quantity, price):
    with open("transactions.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now(), action, asset, quantity, price])

def generate_id():
    return str(uuid.uuid4())[:8]

def buy_asset():
    global balance

    asset = input("Asset: ").upper()

    if asset not in market:
        print("Asset not found.")
        return

    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("Invalid quantity.")
        return

    if qty <= 0:
        print("Invalid quantity.")
        return

    if qty > market[asset]["available"]:
        print("Not enough available.")
        return

    cost = qty * market[asset]["price"]

    if cost > balance:
        print("Insufficient funds.")
        return

    balance -= cost
    market[asset]["available"] -= qty

    if asset not in portfolio:
        portfolio[asset] = {"quantity": 0, "avg_price": 0}

    old_qty = portfolio[asset]["quantity"]
    old_avg = portfolio[asset]["avg_price"]

    new_qty = old_qty + qty

    portfolio[asset]["avg_price"] = (
        (old_qty * old_avg) + (qty * market[asset]["price"])
    ) / new_qty

    portfolio[asset]["quantity"] = new_qty

    tx_id = generate_id()
    transactions.append(f"{tx_id} BUY {asset} {qty} @ {market[asset]['price']}")

    save_transaction("BUY", asset, qty, market[asset]["price"])

    update_market()

    print("Purchase successful!")

def sell_asset():
    global balance

    asset = input("Asset: ").upper()

    if asset not in portfolio:
        print("You do not own this asset.")
        return

    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("Invalid quantity.")
        return

    if qty <= 0:
        print("Invalid quantity.")
        return

    if qty > portfolio[asset]["quantity"]:
        print("Not enough owned.")
        return

    revenue = qty * market[asset]["price"]

    balance += revenue
    portfolio[asset]["quantity"] -= qty
    market[asset]["available"] += qty

    if portfolio[asset]["quantity"] == 0:
        del portfolio[asset]

    tx_id = generate_id()
    transactions.append(f"{tx_id} SELL {asset} {qty} @ {market[asset]['price']}")

    save_transaction("SELL", asset, qty, market[asset]["price"])

    update_market()

    print("Sale successful!")

# =========================
# PORTFOLIO SYSTEM
# =========================

def portfolio_value():
    total = 0

    for asset, info in portfolio.items():
        total += info["quantity"] * market[asset]["price"]

    return total

def view_portfolio():
    print("\nPORTFOLIO")
    print("-" * 60)

    if not portfolio:
        print("Empty portfolio.")
        return

    for asset, info in portfolio.items():
        qty = info["quantity"]
        avg = info["avg_price"]
        current = market[asset]["price"]

        profit = qty * (current - avg)

        print(f"{asset:<10} Qty:{qty:<5} Avg:${avg:.2f} Current:${current} P/L:${profit:.2f}")

    print(f"\nBalance: ${balance:.2f}")
    print(f"Total Portfolio Value: ${portfolio_value():.2f}")

# =========================
# HISTORY SYSTEM
# =========================

def view_history():
    print("\nTRANSACTION HISTORY")
    print("-" * 50)

    for t in transactions:
        print(t)

# =========================
# LEADERBOARD (SIMPLE)
# =========================

users = {
    "Alice": 120000,
    "Bob": 110000,
    "Charlie": 150000
}

def leaderboard():
    print("\nLEADERBOARD")
    print("-" * 30)

    sorted_users = sorted(users.items(), key=lambda x: x[1], reverse=True)

    for i, (user, value) in enumerate(sorted_users, 1):
        print(f"{i}. {user} - ${value}")

# =========================
# SAVE / LOAD PORTFOLIO
# =========================

def save_portfolio():
    with open("portfolio.json", "w") as f:
        json.dump(portfolio, f, indent=4)

def load_portfolio():
    global portfolio
    try:
        with open("portfolio.json", "r") as f:
            portfolio = json.load(f)
    except FileNotFoundError:
        portfolio = {}
        


# =========================
# MAIN PROGRAM
# =========================

load_portfolio()

attempts = 0

while True:
    print("\n=== TRADING SIMULATION ENGINE ===")
    print("1. View Market")
    print("2. Buy Asset")
    print("3. Sell Asset")
    print("4. View Portfolio")
    print("5. Transaction History")
    print("6. Search Asset")
    print("7. Portfolio Value")
    print("8. Leaderboard")
    print("9. Save Portfolio")
    print("10. Register User")
    print("11. Exit")

    choice = input("Choose option: ").strip().lower()

    if choice in ("1", "view market"):
        view_market()
        attempts = 0

    elif choice in ("2", "buy", "buy asset"):
        buy_asset()
        attempts = 0

    elif choice in ("3", "sell", "sell asset"):
        sell_asset()
        attempts = 0

    elif choice in ("4", "portfolio", "view portfolio"):
        view_portfolio()
        attempts = 0

    elif choice in ("5", "history", "transaction"):
        view_history()
        attempts = 0

    elif choice in ("6", "search", "search asset"):
        search_asset()
        attempts = 0

    elif choice in ("7", "value", "portfolio value"):
        print(f"Total Value: ${portfolio_value():.2f}")
        attempts = 0

    elif choice in ("8", "leaderboard"):
        leaderboard()
        attempts = 0

    elif choice in ("9" "save", "save portfolio"):
        save_portfolio()
        print("Saved!")
        attempts = 0

    elif choice in ("10", "register", "register user"):
        register_user()
        attempts = 0

    elif choice in ("11", "exit", "quit"):
        save_portfolio()
        print("closing...")
        break

    else:
        attempts += 1
        remaining = 3 - attempts
        print(f"Invalid option. {remaining} attempt(s) remaining.")

        if attempts == 3:
            print("Too many invalid attempts. Exiting...")
            save_portfolio()
            break