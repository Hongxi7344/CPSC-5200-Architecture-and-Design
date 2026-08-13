class Discount:
    def __init__(self, customer_type):
        self.customer_type = customer_type

    def calculate_discount(self, price):
        if self.customer_type == "regular":
            return price * 0.1  # 10% discount
        elif self.customer_type == "premium":
            return price * 0.2  # 20% discount
        else:
            return 0  # No discount

if __name__ == '__main__':
    # Example customers
    regular_customer = Discount(customer_type="regular")
    premium_customer = Discount(customer_type="premium")
    no_discount_customer = Discount(customer_type="new_customer")

    price = 100

    print(f"Regular customer discount: {regular_customer.calculate_discount(price)}")
    print(f"Premium customer discount: {premium_customer.calculate_discount(price)}")
    print(f"No discount: {no_discount_customer.calculate_discount(price)}")