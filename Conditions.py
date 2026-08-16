mark=int(input("enter your mark"))
if (mark<35):
    print("fail")
else:
    print("pass")

income = int(input("what s your income"))
if (income>7000):
    print("scolership is avilable")
else:
    print("scolership is not available")

print(15%2)

n1 = int(input("Enter a number: "))

devidednumber1 = n1 % 3
devidednumber2 = n1 % 5

if (devidednumber1 == 0 and devidednumber2 == 0):
    print("this number is devisable by 3 and 5")
else:
    print("it is not devisable by 3 and 5")

aNumber = int(input("Enter a number to find even or odd: "))
if(aNumber % 2 == 0):
    print("this number is an even number")
else:
    print("this number is an odd number")

marksOfTheStudent = int(input("Enter your exam marks: "))

if(marksOfTheStudent<35):
    print("Poor student")
elif(marksOfTheStudent>=35 and marksOfTheStudent<75):
    print("Avarage student")
elif(marksOfTheStudent>=75 and marksOfTheStudent<=100):
    print("Good student")
else:
    print("Invalid number")

#Mini calculator

number1 = int(input("Enter your first number: "))
Operator = input("What kind of operation would you like to do (+, -, *, /): ") 
number2 =  int(input("Enter your second number: "))

if(Operator == "+" ):
    print(number1 + number2)
elif(Operator == "-" ):
    print(number1 - number2)
elif(Operator == "*" ):
    print(number1 * number2)
else:
    print(number1 / number2)
#End of mini calculator 

#Score percentage

score = int(input("Enter your score percentage: "))

if(score > 70):
    nameS = input("Enter your name: ")
    ageS = int(input("Enter your age: "))
    print(nameS, ageS, "you are eligible")
else:
    print("Your are not eligible")
#End of score percentage

#Get load

salary = int(input("Enter your salary: "))
age = int(input("Enter your age: "))

if(salary > 20000 or age < 25): 
    loanAmount = int(input("How much money would you like to get: "))
    if(loanAmount < 50000):
        print("You can get that money after two days")
    else:
        print("Your are not eligible to get more than 50000")
else:
    print("you are not eligible")
#End of get load

#Average marks

mark1 = int(input("Enter your mark 1: ")) 
mark2 = int(input("Enter your mark 2: ")) 
mark3 = int(input("Enter your mark 3: ")) 
mark4 = int(input("Enter your mark 4: ")) 
mark5 = int(input("Enter your mark 5: ")) 

totalMarks = mark1 + mark2 + mark3 + mark4 + mark5
averageMark = totalMarks / 5

if(averageMark < 35):
    print("Additional class is required")
else:
    print("The average mark is fine")