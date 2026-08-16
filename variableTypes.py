class phone: 
    def __init__(self, brand, price, color) -> None:
        self.brand = brand 
        self.price = price
        self.color = color
    def display(self):
        print("Brand: ", self.brand)
        print("Price: ", self.price)
        print("Color: ", self.color)

samsung = phone("Samsung", "10000", "Blue")
apple = phone("Apple", "12000", "MateBlack")

apple.display()

#Using class variable to define a value that are same in every objects.

class mobile:
    color = "Black"  #Class variable
    def __init__(self, brand, price) -> None:
        self.brand = brand 
        self.price = price
    def display(self):
        print("Brand: ", self.brand)
        print("Price: ", self.price)
        print("Color: ", self.color)

samsung = mobile("Samsung", "10000")
apple = mobile("Apple", "12000")

apple.display()

#If it is necessary we can change the class variable at any time. 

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