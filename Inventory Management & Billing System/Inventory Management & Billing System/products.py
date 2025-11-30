import csv
import os
from utils import get_valid_input


os.makedirs("data",exist_ok=True)

PRODUCTS_FILE = 'data/products.csv'

def load_products():
    try:
        with open(PRODUCTS_FILE, newline='') as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []

def save_products(products):
    with open(PRODUCTS_FILE, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['id', 'name', 'price', 'stock'])
        writer.writeheader()
        writer.writerows(products)

def product_menu():
    while True:
        print("\n--- Product Management ---")
        print("1. Add Product")
        print("2. Update Product")
        print("3. Delete Product")
        print("4. Search Product")
        print("5. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == '1':
            add_product()
        elif choice == '2':
            update_product()
        elif choice == '3':
            delete_product()
        elif choice == '4':
            search_product()
        elif choice == '5':
            break
        else:
            print("Invalid choice.")

def add_product():
    products = load_products()
    new_id = str(len(products) + 1)
    name = input("Product name: ")
    price = get_valid_input("Price: ", float)
    stock = get_valid_input("Stock quantity: ", int)
    products.append({'id': new_id, 'name': name, 'price': str(price), 'stock': str(stock)})
    save_products(products)
    print("Product added.")

def update_product():
    products = load_products()
    pid = input("Enter product ID to update: ")
    for p in products:
        if p['id'] == pid:
            p['name'] = input(f"New name ({p['name']}): ") or p['name']
            p['price'] = str(get_valid_input(f"New price ({p['price']}): ", float))
            p['stock'] = str(get_valid_input(f"New stock ({p['stock']}): ", int))
            save_products(products)
            print("Product updated.")
            return
    print("Product not found.")

def delete_product():
    products = load_products()
    pid = input("Enter product ID to delete: ")
    products = [p for p in products if p['id'] != pid]
    save_products(products)
    print("Product deleted.")

def search_product():
    products = load_products()
    keyword = input("Enter product name or ID: ").lower()
    results = [p for p in products if keyword in p['name'].lower() or keyword == p['id']]
    for p in results:
        print(p)
