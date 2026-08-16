class laptop():
    chargerType = "C Type"

    def __init__(self) -> None:
        self.Brand = ""
        self.price = 34

    def setPrice(self, price):
        self.price = price

    def getPrice(self):
        print(self.price)

    @classmethod #this defines the bellow content is based on class method so that is not nesassary to define the class name when printing 
    def setChargerType(cls):                                                                                  # |
        cls.chargerType = "B type"                                                                            # |  
        print("Charger Type has changed to ", cls.chargerType)                                                # |
                                                                                                              # |
hp = laptop()                                                                                                 # |
hp.setPrice(20000)                                                                                            # |
hp.getPrice()                                                                                                 # |
                                                                                                              # *
laptop.setChargerType() #------------------------------------------------------------------------------------> Here