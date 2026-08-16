#Find area of a square 
def areaOfASquare(height, length):
        area = height * length
        print(area)

heightInput = int(input("Input the height of the rectangle: "))
lengthInput = int(input("Input the length of the rectangle: "))

areaOfASquare(heightInput, lengthInput)

#Find area of a triangle 

def areaOfATriangle(height, lengthOfBase):
        area = height * lengthOfBase / 2 
        print(area)

heightInput = int(input("Input the height of the triangle: "))
lengthOfBaseInput = int(input("Input the base length of the triangle: "))

areaOfATriangle(heightInput, lengthOfBaseInput)

#Find the area of a circle

pie = 22 / 7

def areaOfACircle(radius):
        area = pie * radius * radius
        print(area)

radiusOfCircle = int(input("Input the radius of the circle: "))

areaOfACircle(radiusOfCircle)

#Find the capacity of a cuboid 

def capacityOfACuboid(height, length, width):
        capacity = height * length * width
        print(capacity)

heightInput = int(input("Input the height of the cuboid: "))
lengthInput = int(input("Input the length of the cuboid: "))
widthInput = int(input("Input the width of the cuboid: "))

capacityOfACuboid(heightInput, lengthInput, widthInput)

#Find the capacity of a cone

pie = 22 / 7 

def capacityOfACone(height, radius):
        areaOfBase = pie * radius * radius
        capacity = areaOfBase * height / 3 
        print(capacity)

heightInput = int(input("Input the height of the cone: "))
radiusOfBaseInput = int(input("Input the radius of the base: "))

capacityOfACone(heightInput, radiusOfBaseInput)