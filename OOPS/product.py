class Product:
    def __init__(self,id, name, price, quantity,discount_percentage):
        self.id = id
        self.name = name
        self.price = price
        self.quantity = quantity
        self.discount_percentage = discount_percentage

    def total_value(self):
        return self.price * self.quantity

    def apply_discount(self):
        
        return self.price - (self.discount_percentage / 100) * self.price


    def display_product(self):
        print("Product ID:", self.id)
        print("Product Name:", self.name)
        print("Price:", self.price)
        print("Quantity:", self.quantity)
        print("Total Value:", self.total_value())
        print ("--------------------------------------------------")
        print("discount", self.discount_percentage)
        self.discounted_price = self.total_value() - self.apply_discount(    )
        print("After applying discount:", self.discounted_price)

p1 = Product("P001", "Laptop", 50000, 5, 10)
p1.display_product()