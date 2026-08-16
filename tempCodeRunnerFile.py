class telephone:
    color = "Black"  #Class variable
    def __init__(self, brand, price) -> None:
        self.brand = brand 
        self.price = price
    def display(self):
        print("Brand: ", self.brand)
        print("Price: ", self.price)
        print("Color: ", self.color)

telephone.color = "Red" #changing the default value

samsung = telephone("Samsung", "10000")
apple = telephone("Apple", "12000")

apple.display()