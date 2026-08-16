class laptop1:
    def __init__(self):
        print("demo")
    def aytham(self):
        print("Nothing")

init = laptop1()

#Constructor is default functions in python that automatically called
#The main purpose of the constructor is to initialize or assign data members of that class

#Example

class laptop2:
    def __init__(self) -> None:
        self.price = 0
        self.processor = ""
        self.ram1 = ""

hp = laptop2()

hp.price = 20000
hp.processor = "i9"
hp.ram1 = "16"

print(hp.ram1)

#Example 2

class laptop:
    def __init__(self) -> None:
        self.ram = 0
        self.memory = 0
    def display(self):
        print("RAM: ", self.ram,"GB")
        print("Memory: ", self.memory, "GB")

hp = laptop()

hp.ram = 16
hp.memory = 128

hp.display()

#creating empty class 

class nothing:
    pass

#creating a class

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

#instance variables are the variables used in constructors 