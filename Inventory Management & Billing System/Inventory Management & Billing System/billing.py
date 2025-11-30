import os
from datetime import datetime

BILLS_DIR = 'data/bills'

def generate_bill(cart):
    if not os.path.exists(BILLS_DIR):
        os.makedirs(BILLS_DIR)
    total = sum(item['price'] * item['quantity'] for item in cart)
    filename = f"{BILLS_DIR}/bill_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, "w",encoding="utf-8") as f:
        f.write("=== BILL ===\n")
        for item in cart:
            f.write(f"{item['name']} x {item['quantity']} = ₹{item['price'] * item['quantity']:.2f}\n")
        f.write(f"\nTotal: ₹{total:.2f}\n")
    print(f"Bill saved to {filename}")
