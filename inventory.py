import sqlite3

connection = sqlite3.connect("inventory.db")
cursor = connection.cursor()

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Products (
    proId INTEGER PRIMARY KEY AUTOINCREMENT,
    proName TEXT NOT NULL,
    proCount INTEGER NOT NULL CHECK (proCount >= 0),
    proPrice REAL NOT NULL CHECK (proPrice >= 0),
    proCountry TEXT NOT NULL,
    proSerial TEXT NOT NULL UNIQUE,
    isActive INTEGER NOT NULL DEFAULT 1 CHECK (isActive IN (0, 1))
)
""")
connection.commit()


def get_non_empty_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def get_non_negative_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >= 0:
                return value
            print("Please enter a number that is 0 or greater.")
        except ValueError:
            print("Please enter a valid whole number.")


def get_non_negative_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Please enter a number that is 0 or greater.")
        except ValueError:
            print("Please enter a valid number.")


def add_product():
    name = get_non_empty_text("Enter product name: ")
    quantity = get_non_negative_int("Enter stock quantity: ")
    price = get_non_negative_float("Enter product price: ")
    country = get_non_empty_text("Enter product country: ")
    serial = get_non_empty_text("Enter product serial number: ")

    try:
        cursor.execute("""
        INSERT INTO Products (proName, proCount, proPrice, proCountry, proSerial)
        VALUES (?, ?, ?, ?, ?)
        """, (name, quantity, price, country, serial))
        connection.commit()
        print("Product added successfully!")
    except sqlite3.IntegrityError:
        print("Error: This serial number already exists.")


def show_products():
    cursor.execute("SELECT * FROM Products ORDER BY proId")
    products = cursor.fetchall()

    if not products:
        print("No products found.")
        return

    print("\n--- Product List ---")
    for product in products:
        print(
            f"ID: {product[0]} | Name: {product[1]} | "
            f"Quantity: {product[2]} | Price: {product[3]:.2f} | "
            f"Country: {product[4]} | Serial: {product[5]} | "
            f"Active: {product[6]}"
        )


def search_product():
    serial = get_non_empty_text("Enter product serial number: ")
    cursor.execute("SELECT * FROM Products WHERE proSerial = ?", (serial,))
    product = cursor.fetchone()

    if product:
        print("\nProduct found:")
        print(product)
    else:
        print("Product not found.")


def update_product():
    serial = get_non_empty_text("Enter product serial number: ")
    cursor.execute("SELECT * FROM Products WHERE proSerial = ?", (serial,))
    product = cursor.fetchone()

    if not product:
        print("Product not found.")
        return

    quantity = get_non_negative_int("Enter new stock quantity: ")
    price = get_non_negative_float("Enter new product price: ")

    cursor.execute("""
    UPDATE Products
    SET proCount = ?, proPrice = ?
    WHERE proSerial = ?
    """, (quantity, price, serial))
    connection.commit()
    print("Product updated successfully!")


def delete_product():
    serial = get_non_empty_text("Enter product serial number: ")
    cursor.execute("SELECT * FROM Products WHERE proSerial = ?", (serial,))
    product = cursor.fetchone()

    if not product:
        print("Product not found.")
        return

    confirm = input("Are you sure you want to delete this product? (y/n): ").strip().lower()
    if confirm != "y":
        print("Delete cancelled.")
        return

    cursor.execute("DELETE FROM Products WHERE proSerial = ?", (serial,))
    connection.commit()
    print("Product deleted successfully!")


def main():
    while True:
        print("\n===== Product Inventory Management =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            show_products()
        elif choice == "3":
            search_product()
        elif choice == "4":
            update_product()
        elif choice == "5":
            delete_product()
        elif choice == "6":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please try again.")


try:
    main()
finally:
    connection.close()