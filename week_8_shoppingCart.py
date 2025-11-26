class Product:
    def __init__(self, name="none", price=0.0, quantity=0, description="no description"):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.description = description

    def display_cost(self):
        total = self.price * self.quantity
        print(f"{self.name} {self.quantity} @ ${self.price} = ${total}")


class CartSystem:
    def __init__(self, owner="none", date="January 1, 2020"):
        self.owner = owner
        self.date = date
        self.items = []

    def insert_item(self, product):
        self.items.append(product)

    def delete_item(self, product_name):
        for product in self.items:
            if product.name == product_name:
                self.items.remove(product)
                return
        print("Item not found in cart. Nothing removed.")

    def update_item(self, new_product):
        for product in self.items:
            if product.name == new_product.name:
                if new_product.description != "no description":
                    product.description = new_product.description
                if new_product.price != 0.0:
                    product.price = new_product.price
                if new_product.quantity != 0:
                    product.quantity = new_product.quantity
                return
        print("Item not found in cart. Nothing modified.")

    def total_items(self):
        return sum(p.quantity for p in self.items)

    def total_cost(self):
        return sum(p.price * p.quantity for p in self.items)

    def show_cart(self):
        print(f"{self.owner}'s Shopping Cart - {self.date}")
        print(f"Number of Items: {self.total_items()}")
        if not self.items:
            print("SHOPPING CART IS EMPTY")
        else:
            for p in self.items:
                p.display_cost()
            print(f"Total: ${self.total_cost()}")

    def show_details(self):
        print(f"{self.owner}'s Shopping Cart - {self.date}")
        print("Item Descriptions")
        for p in self.items:
            print(f"{p.name}: {p.description}")


def menu(cart):
    choice = ""
    while choice != "q":
        print("\nMENU")
        print("a - Add item to cart")
        print("r - Remove item from cart")
        print("c - Change item quantity")
        print("i - Output items' descriptions")
        print("o - Output shopping cart")
        print("q - Quit")

        choice = input("Select an option:\n")

        if choice == "a":
            print("\nADD ITEM TO CART")
            name = input("Enter the item name:\n")
            description = input("Enter the item description:\n")
            price = float(input("Enter the item price:\n"))
            quantity = int(input("Enter the item quantity:\n"))
            cart.insert_item(Product(name, price, quantity, description))

        elif choice == "r":
            print("\nREMOVE ITEM FROM CART")
            name = input("Enter name of item to remove:\n")
            cart.delete_item(name)

        elif choice == "c":
            print("\nCHANGE ITEM QUANTITY")
            name = input("Enter the item name:\n")
            quantity = int(input("Enter the new quantity:\n"))
            cart.update_item(Product(name, 0.0, quantity))

        elif choice == "i":
            print("\nOUTPUT ITEMS' DESCRIPTIONS")
            cart.show_details()

        elif choice == "o":
            print("\nOUTPUT SHOPPING CART")
            cart.show_cart()

        elif choice == "q":
            break
        else:
            print("Invalid option, try again.")


def main():
    owner = input("Enter customer's name:\n")
    today = input("Enter today's date:\n")
    print(f"\nCustomer name: {owner}")
    print(f"Today's date: {today}")

    cart = CartSystem(owner, today)
    menu(cart)


if __name__ == "__main__":
    main()
