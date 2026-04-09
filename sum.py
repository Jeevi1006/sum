class Product:
    def __init__(self, product_id, name, price):
        self.product_id = product_id
        self.name = name
        self.price = price

class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, product):
        self.items.append(product)
        print(f"Added {product.name} to your cart.")

    def calculate_total(self):
        return sum(item.price for item in self.items)

    def show_cart(self):
        if not self.items:
            print("\nYour cart is empty.")
            return
        print("\n--- Your Current Cart ---")
        for item in self.items:
            print(f"- {item.name}: ${item.price:.2f}")
        print(f"Total: ${self.calculate_total():.2f}")

class OrderSystem:
    def __init__(self):
        # Sample Inventory
        self.inventory = {
            "1": Product("1", "Laptop", 999.99),
            "2": Product("2", "Smartphone", 599.49),
            "3": Product("3", "Headphones", 149.00),
            "4": Product("4", "Monitor", 220.00)
        }
        self.cart = Cart()

    def display_menu(self):
        print("\n--- Available Products ---")
        for p_id, product in self.inventory.items():
            print(f"[{p_id}] {product.name} - ${product.price}")
        print("[V] View Cart | [C] Checkout | [Q] Quit")

    def run(self):
        print("Welcome to the Gemini Express Order System!")
        while True:
            self.display_menu()
            choice = input("\nSelect an option: ").strip().upper()

            if choice in self.inventory:
                self.cart.add_item(self.inventory[choice])
            elif choice == 'V':
                self.cart.show_cart()
            elif choice == 'C':
                self.checkout()
                break
            elif choice == 'Q':
                print("Thank you for visiting!")
                break
            else:
                print("Invalid selection. Please try again.")

    def checkout(self):
        total = self.cart.calculate_total()
        if total == 0:
            print("Cart is empty. Nothing to process.")
            return
        
        self.cart.show_cart()
        confirm = input("\nProceed to payment? (y/n): ").lower()
        if confirm == 'y':
            print(f"\nProcessing ${total:.2f}... Payment Successful!")
            print("Order #1001 confirmed. Have a great day!")
        else:
            print("Order cancelled.")

# Start the application
if __name__ == "__main__":
    app = OrderSystem()
    app.run()