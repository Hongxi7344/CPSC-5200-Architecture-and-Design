class Order:
    def __init__(self, items, quantities, prices):
        self.items = items
        self.quantities = quantities
        self.prices = prices

    def calculate_total(self):
        return sum(q * p for q, p in zip(self.quantities, self.prices))

class OrderPrinter:
    @staticmethod
    def print_order(order):
        print("Order Summary:")
        for item, quantity, price in zip(order.items, order.quantities, order.prices):
            print(f"{item}: {quantity} x {price}")
        print(f"Total: {order.calculate_total()}")

class OrderSaver:
    @staticmethod
    def save_to_database(order):
        print("Saving order to the database...")

if __name__ == '__main__':
    order = Order(items=["Apple", "Banana", "Orange"],
                  quantities=[5, 3, 2],
                  prices=[1.0, 0.5, 0.8])

    OrderPrinter.print_order(order)
    OrderSaver.save_to_database(order)