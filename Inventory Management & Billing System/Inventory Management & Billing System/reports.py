import csv

SALES_FILE = 'data/sales.csv'
PRODUCTS_FILE = 'data/products.csv'

def report_menu():
    while True:
        print("\n--- Reports ---")
        print("1. Daily Sales")
        print("2. Low Stock")
        print("3. Back")
        choice = input("Enter your choice: ")

        if choice == '1':
            daily_sales()
        elif choice == '2':
            low_stock()
        elif choice == '3':
            break

def daily_sales():
    date = input("Enter date (YYYY-MM-DD): ")
    try:
        with open(SALES_FILE, newline='') as f:
            reader = csv.reader(f)
            total = 0
            for row in reader:
                if row[0] == date:
                    print(row)
                    total += float(row[4]) * int(row[3])
            print(f"Total sales: ₹{total:.2f}")
    except FileNotFoundError:
        print("No sales data found.")

def low_stock():
    try:
        with open(PRODUCTS_FILE, newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if int(row['stock']) < 5:
                    print(f"Low stock: only{row['name']} left for ({row['stock']})")
    except FileNotFoundError:
        print("No product data found.")
