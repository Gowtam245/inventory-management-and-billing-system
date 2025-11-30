from products import load_products, save_products
from billing import generate_bill
from utils import get_valid_input
import csv
from datetime import datetime

SALES_FILE = 'data/sales.csv'

def order_menu():
    cart = []
    products = load_products()
    while True:
        print("\n--- Order Menu ---")
        print("1. Add to Cart")
        print("2. View Cart")
        print("3. Checkout")
        print("4. Cancel Order")
        choice = input("Enter your choice: ")

        if choice == '1':
            pid = input("Enter product ID: ")
            quantity = get_valid_input("Quantity: ", int)
            for p in products:
                if p['id'] == pid and int(p['stock']) >= quantity:
                    cart.append({'id': p['id'], 'name': p['name'], 'price': float(p['price']), 'quantity': quantity})
                    p['stock'] = str(int(p['stock']) - quantity)
                    print("Added to cart.")
                    break
            else:
                print("Product not found or insufficient stock.")

        elif choice == '2':
            if not cart:
                print("Cart is empty.")
            else:
                print("\n--- CART ---")
                for item in cart:
                    print(f"{item['name']} x {item['quantity']} = ₹{item['price'] * item['quantity']:.2f}")
                subtotal = sum(item['price'] * item['quantity'] for item in cart)
                print(f"Subtotal: ₹{subtotal}")

        elif choice == '3':
            if cart:
                save_products(products)
                generate_bill(cart)
                save_sales(cart)
                print("Order completed.")
                break
            else:
                print("Cart is empty.")

        elif choice == '4':
            print("Order cancelled.")
            break

def save_sales(cart):
    with open(SALES_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        for item in cart:
            writer.writerow([datetime.now().strftime('%Y-%m-%d'), item['id'], item['name'], item['quantity'], item['price']])
