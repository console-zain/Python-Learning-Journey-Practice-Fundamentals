#Collections
#1.Lists

a = [1, 2, 3, "Zain", True, 8.03, 1] #List No.1
print(type(a))

a.append(100) #add at last
print(a)

a.insert(1, 728) #Insert in a particular location 
print(a)

a[0] = 273 #To replace a value
print(a)

a.pop(2) #To remove a value
print(a)

a.pop() #Remove the last value of the list 
print(a)

b = [0, 88, 62] #List No.2
print(b)

a.extend(b) #Merging 2 Lists
print(a)

#2.Tuple
a = (1, 2, 3, "Zain", True, 8.03, 1) #Tuple No.1
print(type(a))

#Casting tuple t list

b = list(a)
print(type(b)) #Now we can edit all the values in that tuple AKA List

#3.Set
a = {1, 2, 3, "Zain", True, 8.03, 1} #Set No.1
print(type(a))
print(a)

a.add(5) #To add a number in random place 
print(a)

a.remove(3) #To remove a value
print(a)

a.pop() #To remove a random value
print(a)

#4.Dictionaries

a={
    "Name": "Zain",
    "Age": 19,
    "Address": "250, Delgusthenna, Akurana",
    "Favorite food": "[Rice, Curry]"
   }
print(a)

#Modifying dictionary

a["Name"] = "Yoosuf" #To Change a value
print(a["Name"])

a["EyeColor"] = "Brown"
print(a)

a.update({"Age": 12})
a.pop("Age")

del a["Name"]
#del a      #To del a complete dictionary
#print(a)
#a.clear()  #To clear a dictionary totally 

print(a.keys())
print(a.values())


