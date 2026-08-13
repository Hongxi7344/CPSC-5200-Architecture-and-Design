class Order:
    def __init__(self, items, quantities, prices):
        self.items = items
        self.quantities = quantities
        self.prices = prices

    def calculate_total(self):
        return sum(q * p for q, p in zip(self.quantities, self.prices))

    def print_order(self):
        print("Order Summary:")
        for item, quantity, price in zip(self.items, self.quantities, self.prices):
            print(f"{item}: {quantity} x {price}")
        print(f"Total: {self.calculate_total()}")

    def save_to_database(self):
        print("Saving order to the database...")
        # Code to save the order to the database goes here

if __name__ == '__main__':
    order = Order(items=["Apple", "Banana", "Orange"],
                  quantities=[5, 3, 2],
                  prices=[1.0, 0.5, 0.8])

    order.print_order()
    order.save_to_database()