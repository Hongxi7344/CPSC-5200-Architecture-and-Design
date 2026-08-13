from abc import ABC

# Abstract base class for discount strategies
class Discount(ABC):
    def __init__(self, discount_rate=0):
        self.discount_rate = discount_rate

    def calculate_discount(self, price):
        return price * self.discount_rate

# Discount for regular customers
class RegularCustomerDiscount(Discount):
    def __init__(self):
        super().__init__(0.1)  # 10% discount

# Discount for premium customers
class PremiumCustomerDiscount(Discount):
    def __init__(self):
        super().__init__(0.2)  # 20% discount

# No discount
class NoDiscount(Discount):
    def __init__(self):
        super().__init__(0)  # 0% discount

if __name__ == '__main__':
    # Example customers
    regular_customer = RegularCustomerDiscount()
    premium_customer = PremiumCustomerDiscount()
    no_discount_customer = NoDiscount()

    price=100

    print(f"Regular customer discount: {regular_customer.calculate_discount(price)}")
    print(f"Premium customer discount: {premium_customer.calculate_discount(price)}")
    print(f"No discount: {no_discount_customer.calculate_discount(price)}")