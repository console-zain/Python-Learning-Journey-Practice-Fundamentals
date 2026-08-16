class goa:
    name=""
    drink=""
    def party(self):
        print("Lets party...")
    def beach(self):
        print("enjoy beach...")

ramesh = goa()
suresh = goa() 

ramesh.name = "Ramesh"
suresh.name = "Suresh"

print(ramesh.name)
print(suresh.name)

ramesh.drink = "Yes"
suresh.drink = "Not"

print(ramesh.drink)
print(suresh.drink)

ramesh.party()
suresh.beach()

#Real time example for classes and objects 

class laptop:
    price = ""
    processor = ""
    ram = ""

hp = laptop()
lenovo = laptop()
Dell = laptop()

hp.price = "50k"
hp.processor = "Intel i9"
hp.ram = "16GB"

print(hp.price)
