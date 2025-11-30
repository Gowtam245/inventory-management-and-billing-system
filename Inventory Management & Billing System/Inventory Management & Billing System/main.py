from products import product_menu
from orders import order_menu
from reports import report_menu

def main():
    while True:
        print("\n=== Inventory & Billing System ===")
        print("1. Manage Products")
        print("2. Process Orders")
        print("3. View Reports")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            product_menu()
        elif choice == '2':
            order_menu()
        elif choice == '3':
            report_menu()
        elif choice == '4':
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
