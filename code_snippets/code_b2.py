from abc import ABC, abstractmethod

# Abstract base class for discount strategies
class Discount(ABC):
    @abstractmethod
    def calculate_discount(self, price):
        pass

# Discount for regular customers
class RegularCustomerDiscount(Discount):
    def calculate_discount(self, price):
        return price * 0.1  # 10% discount

# Discount for premium customers
class PremiumCustomerDiscount(Discount):
    def calculate_discount(self, price):
        return price * 0.2  # 20% discount

# No discount
class NoDiscount(Discount):
    def calculate_discount(self, price):
        return price * 0

if __name__ == '__main__':
    # Example customers
    regular_customer = RegularCustomerDiscount()
    premium_customer = PremiumCustomerDiscount()
    no_discount_customer = NoDiscount()

    price = 100

    print(f"Regular customer discount: {regular_customer.calculate_discount(price)}")
    print(f"Premium customer discount: {premium_customer.calculate_discount(price)}")
    print(f"No discount: {no_discount_customer.calculate_discount(price)}")