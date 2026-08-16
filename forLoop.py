#for loop 
for i in "apple":
    print(i)

#using "range"
for i in range(5):
    print(i)

#creating 3x table
for i in range(11):
    print(i,"x 3 = ", i * 3)

#Doing questions
#printing the numbers between the numbers that user inputs  
a = int(input("Enter the starting number: "))
b = int(input("Enter the ending number: "))

for i in range(a, b):
    print(i)

#Printing even numbers
for i in range(0, 11):
    if(i % 2 == 0):
        print(i)

#Count the number of even numbers between 1 - 10.
count = 0
for i in range(1, 11):
    if(i % 2 == 0):
        count = count + 1
    
print(count)

#Count the even and odd number between 1 - 10.
oddcount = 0
evencount = 0

for i in range(1, 11):
    if(i % 2 == 0):
        evencount = evencount + 1
    else: 
        oddcount = oddcount + 1

print("Even count: ", evencount)
print("Odd count: ", oddcount)

#counting the numbers which are devisable by 3 and 5 between 1 - 100.
count = 0
for i in range(1, 101):
    if(i % 3 == 0 and i % 5 == 0):
        count = count + 1

print(count)

#Getting sum of the first 5 natural numbers.

sum = 0
for i in range(1, 6):
    sum = sum + i
print(sum)

#Getting 10 inputs from the user and and those numbers.

sum = 0
for i in range(10):
    a = int(input("Enter a number to add"))
    sum = sum + a
avrg = sum / 10
print(avrg)

#Getting 10 inputs from the user and and those numbers using lists.

a = []
print("Enter 10 numbers: ")
for i in range(10):
    a.append(int(input("Enter a number " + str(i + 1) + ": ")))
print(a)

sum = 0
for c in a:
    sum = sum + c
print(sum)

#Getting n terms of natural numbers and find there sum.

a = int(input("Enter how much numbers you want: "))

b = []
for i in range(1, a + 1):
    b.append(i)
print(b)

sum = 0 
for c in b:
    sum = sum + c
print(sum)

#Finding cube of the numbers

a = int(input("Enter a number: "))

b = []
for i in range(1, a + 1):
    print(i,": ", "The cube number of ", i, " is: ", i * i * i)


