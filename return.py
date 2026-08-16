def valueOfA():
    return 10 

a = valueOfA()

print(a)

#Checking password and user name.

s_userName = "EMC"
s_passWord = 123

def validate(username, password):
    if(username == s_userName and password == s_passWord):
        return True
    else: 
        return False

username = input("Enter username: ")
password = int(input('Enter password: '))

print(validate(username, password))

#Doing math in function.

a = int(input("Enter a number for a: "))
b = int(input("Enter a number for b: "))
c = int(input("Enter a number for c: "))

def math(a, b, c):
    return (a+b)*c

print(math(a, b, c))