import products
import store


def list_products(best_buy):
    """Display all active products in the store."""
    active_products = best_buy.get_all_products()

    for index, product in enumerate(active_products, start=1):
        print(f"{index}. ", end="")
        product.show()


def show_total_quantity(best_buy):
    """Display the total quantity of products in the store."""
    print(f"Total items in store: {best_buy.get_total_quantity()}")


def make_order(best_buy):
    """Collect products and quantities, then process the order."""
    active_products = best_buy.get_all_products()
    shopping_list = []

    print("------")
    for index, product in enumerate(active_products, start=1):
        print(
            f"{index}. {product.name}, Price: ${product.price}, "
            f"Quantity: {product.quantity}"
        )
    print("------")
    print("When you want to finish order, enter empty text.")

    while True:
        product_choice = input("Which product # do you want? ")

        if product_choice == "":
            break

        try:
            product_index = int(product_choice) - 1

            if product_index < 0 or product_index >= len(active_products):
                print("Invalid product number!")
                continue

            quantity = int(input("What amount do you want? "))

            shopping_list.append(
                (active_products[product_index], quantity)
            )

            print("Product added to list!\n")

        except ValueError:
            print("Please enter a valid number.")

    if shopping_list:
        try:
            total_price = best_buy.order(shopping_list)
            print(f"Order successful! Total price: ${total_price}")
        except ValueError as error:
            print(f"Order could not be completed: {error}")
    else:
        print("No products selected.")


def start(best_buy):
    """Display the menu and handle the user's choices."""
    print("Welcome to Best Buy!")

    actions = {
        "1": list_products,
        "2": show_total_quantity,
        "3": make_order
    }

    while True:
        print("\n1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        choice = input("Please choose an option: ")

        if choice == "4":
            print("Thank you for shopping at Best Buy. Goodbye!")
            break

        action = actions.get(choice)

        if action:
            action(best_buy)
        else:
            print("Invalid option. Please choose 1, 2, 3 or 4.")


def main():
    """Create the store and start the user interface."""
    product_list = [
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250)
    ]

    best_buy = store.Store(product_list)
    start(best_buy)


if __name__ == "__main__":
    main()

    