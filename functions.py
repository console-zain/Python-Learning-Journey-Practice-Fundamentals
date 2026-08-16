def painter():
    print("Painter")

painter()

#Creating multiple functions.

def add():
    print("--Addition--")
    a = int(input("Enter a number for a: "))
    b = int(input("Enter a number for b: "))
    print(a + b)

def sub():
    print("--subtraction--")
    a = int(input("Enter a number for a: "))
    b = int(input("Enter a number for b: "))
    print(a - b)

def mul():
    print("--multiplication--")
    a = int(input("Enter a number for a: "))
    b = int(input("Enter a number for b: "))
    print(a * b)

def div():
    print("--Division--")
    a = int(input("Enter a number for a: "))
    b = int(input("Enter a number for b: "))
    print(a / b)

div()
add()
sub()
mul()

#passing user inputs to the function.

def findEvenOrOdd(userInput):
    evenOrOdd = userInput / 2
    if(evenOrOdd == 0):
        print("Even")
    else:
        print("Odd")

a = int(input("Enter a number to find the number is even or not: "))
findEvenOrOdd(a)

#Finding pass or fail

def findPassOrFail(marks):
    if(marks > 35):
        print("You are pass the exam")
    else:
        print("You failed the exam")

marks = int(input("Enter your marks: "))

findPassOrFail(marks)

#Printing Range 

def printRange(n1, n2):
    for i in range(n1, n2):
        print(i)

a = int(input("Enter a number for a: "))
b = int(input("Enter a number for b: "))

printRange(a, b + 1 )
