#Understanding while loop

i = 0 
while(i == 0):
    print("the value of i is 0 ")
    i = 1

#Printing 1 to 5.

i = 1
while(i<6):
    print(i)
    i = i + 1

#Printing 10 to 200.

i = 10
a = [] 
while(i<=200):
    a.append(i)
    i = i + 10
print(a)

#Printing numbers in revers order

i = 10
b = []
while(i > 0):
    b.append(i)
    i = i - 1
print(b)

#Finding the factorial of a number

a = int(input("Enter a number: "))

anw = 1
while(a > 0):
    anw = anw * a
    print(a)
    a = a - 1
print(anw)