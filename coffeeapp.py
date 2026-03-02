import sqlite3

# ---------------- DATABASE ---------------- #

conn = sqlite3.connect("coffee_shop.db")
cursor = conn.cursor()

# Create tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    item TEXT,
    quantity INTEGER,
    total REAL
)
""")

conn.commit()


# ---------------- AUTH SYSTEM ---------------- #

class AuthSystem:

    def register(self):
        print("\n--- Register ---")
        username = input("Username: ")
        password = input("Password: ")

        try:
            cursor.execute(
                "INSERT INTO users(username,password) VALUES (?,?)",
                (username, password)
            )
            conn.commit()
            print("✅ Registration successful")
        except:
            print("User already exists!")

    def login(self):
        print("\n--- Login ---")
        username = input("Username: ")
        password = input("Password: ")

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()

        if user:
            print(f"Welcome {username} ☕")
            return username
        else:
            print("Invalid login")
            return None


# ---------------- COFFEE ---------------- #

class Coffee:
    def __init__(self, name, price):
        self.name = name
        self.price = price


# ---------------- ORDER ---------------- #

class Order:
    GST = 0.05

    def __init__(self, username):
        self.username = username
        self.cart = []

    def add_item(self, coffee, qty):
        self.cart.append((coffee, qty))
        print(f"{coffee.name} added.")

    def subtotal(self):
        return sum(c.price * q for c, q in self.cart)

    def total(self):
        return self.subtotal() * (1 + self.GST)

    def show_cart(self):
        if not self.cart:
            print("Cart empty")
            return

        print("\n---- Your Cart ----")
        for i, (coffee, qty) in enumerate(self.cart, 1):
            print(f"{i}. {coffee.name} x{qty}")

        print("Total:", round(self.total(), 2))

    def checkout(self):
        if not self.cart:
            print("Nothing to checkout")
            return

        self.show_cart()
        confirm = input("Confirm order? (y/n): ")

        if confirm.lower() == "y":

            for coffee, qty in self.cart:
                total_price = coffee.price * qty

                cursor.execute("""
                INSERT INTO orders(username,item,quantity,total)
                VALUES (?,?,?,?)
                """, (self.username, coffee.name, qty, total_price))

            conn.commit()
            self.cart.clear()

            print("✅ Order placed successfully!")


# ---------------- ORDER HISTORY ---------------- #

def show_order_history(username):
    print("\n---- Order History ----")

    cursor.execute(
        "SELECT item, quantity, total FROM orders WHERE username=?",
        (username,)
    )

    orders = cursor.fetchall()

    if not orders:
        print("No previous orders.")
        return

    for item, qty, total in orders:
        print(f"{item} x{qty} - ${total}")


# ---------------- MENU ---------------- #

def coffee_menu(username):

    menu = [
        Coffee("Espresso", 2.5),
        Coffee("Latte", 3.5),
        Coffee("Cappuccino", 3.0),
        Coffee("Americano", 2.0)
    ]

    order = Order(username)

    while True:
        print("\n===== Coffee Shop =====")
        for i, coffee in enumerate(menu, 1):
            print(f"{i}. {coffee.name} - ${coffee.price}")

        print("5. View Cart")
        print("6. Checkout")
        print("7. Order History")
        print("8. Logout")

        choice = input("Select option: ")

        if choice in ['1', '2', '3', '4']:
            qty = int(input("Quantity: "))
            order.add_item(menu[int(choice)-1], qty)

        elif choice == '5':
            order.show_cart()

        elif choice == '6':
            order.checkout()

        elif choice == '7':
            show_order_history(username)

        elif choice == '8':
            print("Logging out...")
            break


# ---------------- MAIN ---------------- #

def main():

    auth = AuthSystem()

    while True:
        print("\n====== Coffee System ======")
        print("1. Login")
        print("2. Register")
        print("3. Exit")

        choice = input("Choice: ")

        if choice == "1":
            user = auth.login()
            if user:
                coffee_menu(user)

        elif choice == "2":
            auth.register()

        elif choice == "3":
            print("Goodbye ☕")
            break


if __name__ == "__main__":
    main()
