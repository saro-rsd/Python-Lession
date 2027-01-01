# #Variables

# #String
# first_name = "Sarosha"
# food = "pizza"
# email = "Saro123@fake.com"

# # print(f"Hello {first_name} and your favourite food is {food}. lets communicate with {email} ")

# #Integer 
# age = 21
# numOfStudent = 50

# # print(f"There are {numOfStudent} students age of {age}")


# #Float
# price = 10.99
# gpa = 3.2 

# # print(f"Your gpa is {gpa} and its price is Rs.{price}")


# #Boolean

# is_Student = False

# # if is_Student:
# #     print("You are a student")
# # else:
# #      print("You are not a student")




#Typecasting

# name = "Sarosha Rashmika"
# age = 21
# gpa = 3.4
# is_Student = True

# # print(type(age)) -> <class 'int'>
# age = float(age)
# # print(age) -> 21.0
# # print(type(age)) -> <class 'float'>

# # name = bool(name)
# # print(name) -> True

# name = ""
# name = bool(name)
# # print(name) -> False (empty string)



#input()

# name = input("What is your name ?")
# # print(f"Hello {name}!")

# age = input("How old are you ?")

# # age = age+ -> Error - age is string then it cant increament

# age = int(age)
# age = age+1
# print(f"Your age is {age}")


#Exercises

# length = float(input("enter length : "))
# width = float(input("enter width : "))

# area = length*width
# print(int(area))


# item = input("What item would you like to buy ? ")
# price = float(input("What is the price ? "))
# quantity = int(input("How many would you like to buy ? "))
# total = quantity*price

# print(f"You bought {quantity} of {item} /s ")
# print(f"You have to pay Rs {total}")



#Madlibs game
#word game where you crate a story 
#bby filling in blanks with random words

# adjective1 =  input("Enter an adjective (description) : ")
# noun1 = input ("Enter a noun (person, place , thing) :")
# adjective2 = input ("Enter an adjective (description) :")
# verb1 = input("Enter a verb ending with 'ing' ")
# adjective3 = input ("Enter an adjective (description) :")


# print(f"Today I went to a {adjective1} zoo. ")
# print(f"In an exhibit, I saw a {noun1}")
# print(f"{noun1} was {adjective2} and {verb1}")
# print(f"I was {adjective3}")



#Aurithmetic Operators

# friends = 3

# friends = friends + 1 -> 1
# friends +=  1 -> 1
# friends = friends - 1 -> -1
# friends -=  1 -> -1
# friends = friends * 3 -> 0
# friends *=  1 -> 0
# friends = friends / 2 -> 0
# friends /=  1 -> 0
# friends = friends ** 2 ->  (0 * 0) 
# friends **=  2
# friends = friends % 2 -> 0 (moduler)
# friends %=  1 -> 0

# print(friends)



#Math functions 

# round() -> round number
# abs() -> absolute value from 0 to number
# pow() -> 4*4*4
# max() -> maximum value
# min() -> minimum value


# import math -> import math class that have special maths functions

# print(math.pi)
# print(math.e)

# math.sqrt() -> squreroot function
# math.ceil(9.1) -> rounded up (10)
# math.floor(9.9) -> rounded down (9)


#if else

# age = int(input("Enter your age ? "))

# if age> 100:
#     print("You are too old to sign up")
# elif age < 0:
#     print("You haven't been born yet")
# elif age>=18:
#     print("You are now signed up!")
# else:
#     print("You must be 18+ to sign up")


#logical operators -> or , and , not

# temp = 25
# is_sunny = False


# if temp>=25 or is_sunny:
#     print("Good weather")
# else :
#     print("Not good weather")


# if temp>=25 and not is_sunny:
#     print("Good weather")
# else :
#     print("Not good weather")



# if temp>=25 or not is_sunny:
#     print("Good weather")
# else :
#     print("Not good weather")



#Condition expression -> ternary operators

# print(X if condition else Y)

# print("Positive" if 18>0 else "Negative")
# print("Positive" if -5>0 else "Negative")

# user_role = "admin"

# accessLevel = "Full Access" if user_role == "admin" else "Limited Access"
# print(accessLevel)




#String functions

# name = input("Enter your name : ")

# # result = len(name) -> give int result how many characters in name with spaces
# result = name.find(" ") -> find spaces in the name
# result = name.find("a") -> find a characters in the name
# result = name.rfind("a") -> location of character 'a'  (name characters locate 0 - name length)
# result = name.capitalize() -> capitalize first character (even there was tow words)
# result = name.upper() -> full name capitalize
# result = name.lower() -> full name lowercase
# result = name.isdigit() -> name has any digits
# result = name.isalpha() -> name has any alpha characters (A-Z) - if there was any spaces or digits output is 'False'

# phone_number = input("Enter your phone number : ")

# result = phone_number.count("-") -> output how many '-' are there
# result = phone_number.replace("-" , "#") -> output replace '-' to '#'

# print(result)





#indexing

# creadit_number = 123-456-789

# [start : end : step]

# get by index, 
#         creadit_number[0] - first character (1) <- 0 index
#         creadit_number[:4] - 4 character (4) <- 4 index
#         creadit_number[5:9] - 5th to 9th characters (56-78) <- 5 index to 9 index
#         creadit_number[5:] - 5th to end characters (56-789) <- 5 index to end point
#         creadit_number[-1] - last index (9) <- -1 index - last index
#         creadit_number[-3] - last three index (7) <- -3 index - last to begin third index
#         creadit_number[::3] - third by third characters (1-68) <- 0 , - , 6 , 9 indexes





# #format specifies {value : flags}

# price1 = 3.14159
# price2 = -987.65
# price3 = 12.34

# # flags mean -> format specifies

# print(f"price 1 is {price1:.2f}")  # -> 3.14 //. need to begin if we specify type 2 mean rounded to 2 decimal places , f mean floating point 
# print(f"price 2 is {price2:.3f}") # -> -987.650 // add 0 to third decimal place
# print(f"price 3 is {price3:10}") # ->     12.34 // there are 10 characters since begin (add spaces to begin)
# print(f"price 3 is {price3:010}") # -> 0000012.34 // add 0 to begin and there are 10 characters
# print(f"price 3 is {price3:<10}") # -> 12.34     // spaces after number
# print(f"price 3 is {price3:>10}") # ->     12.34 // spaces before number
# print(f"price 3 is {price3:^10}") # ->  12.34   //center number
# print(f"price 3 is {price3:+}") # -> +12.34 (if it negative number -> it shows as negative -12.34)
# print(f"price 2 is {price3:,}") # -> 9,872,548,214.23


#While loop

# name = input("Enter your name : ")

# while name == "":
#     print("Name can not be empty")
#     name = input("Enter your name : ")

# print(f"Hello {name}")




#Python compound interest calculate

# principal = 0
# rate = 0
# time = 0

# while True :
#     principal = float(input("Enter the principal ammount : "))
#     if principal <= 0:
#         print("Principal can not be less than or equal to zero")
#     else:
#         break

# while True:
#     rate = float(input("Enter the rate ammount : "))
#     if rate <= 0:
#         print("Rate can not be less than or equal to zero")
#     else:
#         break

# while True :
#     time = int(input("Enter the time in years : "))
#     if time <= 0:
#         print("Time can not be less than or equa; to zero")
#     else:
#         break

# total = principal * pow ((1+ rate / 100), time)
# print(f"Balance after {time} years/s: Rs.{total:.2f}")



#for loops


# for i in range(1, 11):
#     print(i)

# for i in reversed(range(1, 11)):
#     print(i)
# print("Happy New Year !")


# for i in range(1 , 11, 3):
#     print(i)

# credit_card = "123-456-789"

# for i  in credit_card:
#     print(i)

# for i in range (1,21):
#     if i == 13:
#         continue
#     elif i == 16:
#         break
#     else :
#         print(i)




#time class import and use

# import time


# myTime = int(input("Enter the time in seconds : "))

# for i in range(myTime, 0, -1):
#     seconds = i % 60
#     minutes = int ( i / 60 )%60
#     hours = int (i / 3600)
#     print(f"{hours:02}:{minutes:02}:{seconds:02}")
#     time.sleep(1)

# print("Time's up!")


#nested loop (outer , inner)

# for x in range (3):
#     for y in range (1 , 10):
#         print(y, end="")
#     print()



#collection List[] , Set{} , Tple()

# fruits = ["apple", "grapes", "mangoe", "pineapple", "orange"]
# print(fruits)
# print(fruits[1])
# print(len(fruits))
# print("coconut" in fruits)
# fruits.append("coconut")
# print(fruits)
# fruits.remove("mangoe")
# print(fruits)
# fruits.insert(0 , "banana")
# print(fruits)
# fruits.sort()
# print(fruits)
# fruits.reverse()
# print(fruits)
# fruits.clear()
# print(fruits)
# print(fruits.index("apple"))

# fruits = {"apple", "grapes", "mangoe", "pineapple", "orange"} #-> unordered and immutable  but add remove ok , not dupplicates

# print(fruits)
# # fruits.append("banana") -> cannot
# print(len(fruits))
# print("pineapple" in fruits)
# fruits.add("banana")
# print(fruits)
# fruits.clear()
# print(fruits)

# fruits = ("apple", "grapes", "mangoe", "pineapple", "orange") #-> orderd and unchangeble. duplicates ok. faster



#Shopping cart program

# foods = []
# prices = []
# total = 0

# while True:
#     food = input("Enter a food to buy (q to quit) : ")
#     if food == "q"  or food == "Q": # food.lower() == "q" 
#         break
#     else:
#         price = float(input(f"Enter the price of a {food} : Rs. "))
#         foods.append(food)
#         prices.append(price)

# print("-----------Your Bill Is-----------")
# for i in range(len(foods)):
#     print(f"You buy {foods[i]:<15}  Rs.{prices[i]:.2f}")

    
#dictionary {key : value}


# capitals = {"USA": "Washington D.C.", "India": "New Delhi", "China": "Beijing", "Russia": "Moscow"}

# # print(dir(capitals)) # -> show all methods of dictionary
# print(capitals.get("USA"))
# print(capitals.get("India"))
# print(capitals.get("Japan"))

# capitals.update({"Germany": "Berlin"})
# print(capitals)

# capitals.pop("China")
# print(capitals)

# print(capitals.keys())

# for key, value in capitals.items():
#     print(f"{key} : {value}")


# import random

# # number = random.randint(1, 6)
# number = random.random()*100
# print(number)

#functions

# def happy_birthday(name):
#     print(f"Happy Birthday {name} !")

# happy_birthday("Sarosha")


#default arguments

# def net_price(list_price, discount=0,tax=0.05):
#     return list_price * (1 - discount) * (1 + tax)

# print(net_price(100))

# print(net_price(100,0.1))
# print(  net_price(100,0.1,0))
# print(net_price(100, tax=0.1)) # -> 110.


#keyword arguments

# def hello(greeting, title , first , last):
#     print(f"{greeting}, {title} {first} {last}!")

# hello("Hello", title="Mr.", first="Sarosha", last="Rashmika")
# hello("Hello", title="Mr.", last="Rashmika", first="Sarosha")

#Arbitrary arguments -> args and kwargs *

# def add(a,b):
#     return a+b

#print(add(5,10))

# def add(*nums):
#     total =0
#     for num in nums:
#         total += num
#     return total


# print(add(5,10,4,6,7,8,9))


# def print_address(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key:10} : {value}")

# print_address(city="Colombo", state="Western", country="Sri Lanka")


# def shipping_label(*args, **kwargs):
#     print("Shipping Label:")
#     print("----------------")
#     for arg in args:
#         print(arg , end=" ")
#     print()
#     print(f"{kwargs.get('street')},{kwargs.get('city')}")
#     print(f"{kwargs.get('state')},{kwargs.get('country')}")



# shipping_label("Mr.","Sarosha" , "Rashmika" ,"II",
#               street = "123 Main St",
#               city = "Colombo",
#               state = "Western",
#               country = "Sri Lanka")



#Iterable

# numbers = (1,2,3,4,5,6)

# for number in reversed(numbers):
#     print(number , end=" ")


#List comprehension
#[expression for value in iterable if condition]

# double =[]
# for x in range (1,11):
#     double.append(x*2)


# doubles =[x * 2 for x in range (1,11)]
# print(doubles)

# fruits = ["apple" , "orange" , "banana"]
# fruits = [fruits.upper() for fruits in fruits]
# print(fruits)


# fruits = [fruits.upper() for fruits in ["apple" , "orange" , "banana"]]
# print(fruits)

# fruits = ["apple" , "orange" , "banana"]
# fruit_chars = [fruits[0] for fruits in fruits]
# print(fruit_chars)

# numbers = [1,2,-3,6,9,-8,-4]
# positive_numbers = [num for num in numbers if num>=0]
# print(positive_numbers)
# negative_numbers = [num for num in numbers if num<0]
# print(negative_numbers)

# grades = [85,42,79,90,56,61,30]
# passing_grades = [grade for grade in grades if grade >=60]
# print(passing_grades)


# match-case (swithch)

# def is_weekday(day):
#     match day:
#         case "Monday":
#             return True
#         case "Tuesday":
#             return True
#         case "Sunday":
#             return False
#         case _:             #(default)
#             return "It is not a day"


#module -> import module

# import math 
# print(math.pi)

# import math as m
# print(m.pi)

#from <module> import <specific>

# from math import pi
# print(pi)

# from math import e #(if we dnk specific type)

# a,b,c,d,e = 1,2,3,4,5

# print(e ** a)
# print(e ** b)
# print(e ** c)
# print(e ** d)
# print(e ** e)

# import math 


# a,b,c,d,e = 1,2,3,4,5

# print(math.e ** a)
# print(math.e ** b)
# print(math.e ** c)
# print(math.e ** d)
# print(math.e ** e)


#variable scope
# scope resolution -> (LEGB) local->enclosed->global->built in

# def func1():
#     a =1
#     print(a)

# def func2():
#     b=2
#     print(b)

# def func1():
#     a =1
#     print(b) -> cant error

# def func2():
#     b=2
#     print(a) -> cant error

# def func1():
#     a = 1
#     print(a)

# def func2():
#     a = 2
#     print(a)


# def func1():
#     print(a)

# def func2():
#     print(b)

# a = 3

# func1() 
# func2()

#if __name__ == __main__:

#Encryption Programme

# import random
# import string

# chars = "" + string.punctuation + string.digits + string.ascii_letters

# chars = list(chars)
# key = chars.copy()

# random.shuffle(key)

# #Encrypt
# plain_text = input("Enter a message to encrypt : ")
# cyber_text = ""

# for letter in plain_text:
#     index = chars.index(letter)
#     cyber_text += key[index]

# print(f"Encrypted message : {cyber_text}")


# #Dencrypt
# cyber_text = input("Enter a message to dencrypt : ")
# plain_text = ""

# for letter in cyber_text:
#     index = key.index(letter)
#     plain_text += chars[index]

# print(f"Dencrypted message : {plain_text}")


#OOP -> Object Oriented Programe
#Class = blueprint


# from car import Car

# car1 =  Car("Toyota", 2020, "Red", True)
# car2 =  Car("Honda", 2021, "Blue", False)
# car3 =  Car("Nissan", 2022, "Black", True)

# print(f"Car1 : {car1.model} , {car1.year} , {car1.color}, {car1.for_sale}")
# print(f"Car2 : {car2.model} , {car2.year} , {car2.color}, {car2.for_sale}")
# print(f"Car3 : {car3.model} , {car3.year} , {car3.color}, {car3.for_sale}")

# car1.drive()
# car2.drive()
# car3.drive()

# car1.stop()
# car2.stop()
# car3.stop()


# class Student:

#     class_year = 2024
#     university = "University of Colombo"

#     def __init__(self,name, age):
#         self.name = name
#         self.age = age

# student1 = Student("Sarosha", 21)
# student2 = Student("Rashmika", 22)

# print(student1.name, student1.age , student1.class_year, student1.university)
# print(student2.name, student2.age)
# print(Student.class_year, Student.university)


#Inheritance

# class Animal:
#     def __init__(self,name):
#         self.name = name

#     def eat(self):
#         print(f"{self.name} is eating.")

#     def sleep(self):
#         print(f"{self.name} is sleeping.")

# class Dog(Animal):
#     pass

# class Cat(Animal):
#     pass

# class Mouse(Animal):
#     pass

# dog = Dog("Scooby")
# cat = Cat("Tom")
# mouse = Mouse("Jerry")

# print(dog.name)
# print(cat.name)
# print(mouse.name)


#multiple inheritance
#multiple inheritance is a feature of object-oriented programming languages in which a class can inherit attributes and methods from more than one parent class. This allows for greater flexibility and code reuse, as a subclass can combine the functionality of multiple parent classes.

# class Animal:
#     def __init__(self,name):
#         self.name = name

#     def eat(self):
#         print(f"{self.name} is eating.")

#     def sleep(self):
#         print(f"{self.name} is sleeping.")

# class Prey (Animal):
#     def flee(self):
#         print(f"{self.name} is fleeing.")

# class Predator (Animal):
#     def hunt(self):
#         print(f"{self.name} is a hunting.")

# class Rabbit( Prey):
#     pass

# class Hawk(Predator):
#     pass

# class Fish(Prey, Predator):
#     pass

# rabbit = Rabbit("Bugs")
# hawk = Hawk("Swoop")
# fish = Fish("Nemo")

# rabbit.eat()
# hawk.hunt()


#super() function
#super() function is a built-in function in Python that allows you to call methods from a parent class in a child class. It is commonly used in object-oriented programming to access and extend the functionality of a parent class.

# class Shape:
#     def __init__(self,color,is_filled):
#         self.color = color
#         self.is_filled = is_filled

#     def desc(self):
#         print(f"This is a {self.color} shape and it is {'filled' if self.is_filled else 'not filled'}.")
    

# class Circle(Shape):
#     def __init__(self,color,is_filled,radius):
#         super().__init__(color ,is_filled)
#         self.radius = radius

#     def desc(self):
#         print(f"It is a circle with an area of {3.14 * self.radius * self.radius} square units.")
#         super().desc()

# class Square(Shape):
#     def __init__(self,color,is_filled,width):
#         super().__init__(color ,is_filled)
#         self.width = width
    
#     def desc(self):
#         super().desc()
#         print(f"It is a square with an area of {self.width * self.width} square units.")

# class Triangle(Shape):
#     def __init__(self,color,is_filled,width,height):
#         super().__init__(color ,is_filled)
#         self.width = width
#         self.height = height

#     def desc(self):
#         print(f"It is a triangle with an area of {0.5 * self.width * self.height} square units.")


# circle = Circle(color="Red", is_filled=True, radius=5)
# square = Square(color="Blue", is_filled=False, width=10)
# triangle = Triangle(color="Green", is_filled=True, width=8, height=6)

# circle.desc()
# square.desc()
# triangle.desc()

# print(f"Circle color: {circle.color}, Filled: {circle.is_filled}")
# print(f"Square color: {square.color}, Filled: {square.is_filled}")


#Polymorphism
#Polymorphism is a concept in object-oriented programming that allows objects of different classes to be treated as objects of a common superclass. It enables the same method or function to behave differently based on the object that invokes it. In Python, polymorphism can be achieved through method overriding and duck typing.

#Inheritance and method overriding

# from abc import ABC , abstractmethod

# class Shape:

#     @abstractmethod
#     def area(self):
#         pass

# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return 3.14 * self.radius ** 2

# class Square(Shape):
#     def __init__(self,width):
#         self.width = width

#     def area(self):
#         return self.width ** 2

# class Triangle(Shape):
#     def __init__(self,width,height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return 0.5 * self.width * self.height

# class Pizza(Circle):
#     def __init__(self,topping,radius):
#         super().__init__(radius)
#         self.topping = topping

# shapes = [Circle(4), Square(5), Triangle(6,7), Pizza("Pepperoni", 8)]

# for shape in shapes:
#     print(f"{shape.area()} square units")


#Duck typing
#Duck typing is a concept in Python where the type or class of an object is less important than the methods it defines. If an object has the required methods and attributes, it can be used in any context where that type of object is expected, regardless of its actual class.

# class Animal:
#     alive = True

# class Dog(Animal):
#     def speak(self):
#         print("Woof!")
        
# class Cat(Animal):
#     def speak(self):
#         print("Meow!")

# class Car:
#     alive = False

#     def speak(self):
#         print("Beep beep!")

# animals = [Dog(), Cat(), Car()]

# for animal in animals:
#     animal.speak()  # This will raise an AttributeError for the Car object

#     Traceback (most recent call last):
#   File "c:\AA iCET Projects\Python Programming\Training\main.py", line 915, in <module>
#     animal.speak()  # This will raise an AttributeError for the Car object
#     ^^^^^^^^^^^^
# AttributeError: 'Car' object has no attribute 'speak'

# for animal in animals:
#     animal.speak()
#     print(animal.alive) # This will raise an AttributeError for the Car object
 
#     Traceback (most recent call last):
#   File "c:\AA iCET Projects\Python Programming\Training\main.py", line 915, in <module>
#     animal.speak()  # This will raise an AttributeError for the Car object
#     ^^^^^^^^^^^^
# AttributeError: 'Car' object has no attribute 'speak'


# for animal in animals:
#     animal.speak() 
#     print(animal.alive)  





#Static methods and class methods
#Static methods and class methods are two types of methods in Python that are associated with a class rather than an instance of the class. They are defined using decorators and serve different purposes.

#Instance methods: These are the most common type of methods in Python classes. They take self as the first parameter, which refers to the instance of the class. Instance methods can access and modify instance attributes and are called on instances of the class.

#Static methods: These methods do not take self as the first parameter and are defined using the @staticmethod decorator. They cannot access or modify instance attributes, and they are called on the class itself rather than an instance. Static methods are used for utility functions that don't require access to instance data.

#Class methods: These methods take the class itself as the first parameter (conventionally named cls) and are defined using the @classmethod decorator. They can access and modify class attributes and are called on the class itself rather than an instance. Class methods are often used to create alternative constructors for a class.

# class Employee:

#     def __init__(self, name, position):
#         self.name = name
#         self.position = position

#     def get_info(self):
#         return f"{self.name} is a {self.position}."

#     @staticmethod
#     def is_valid_position(position):
#         valid_positions = ["Manager", "Engineer", "Designer", "Intern"]
#         return position in valid_positions

# employee1 = Employee("Alice", "Engineer")
# employee2 = Employee("Bob", "Manager")
# employee3 = Employee("Charlie", "CEO")

# print(Employee.is_valid_position("Manager"))  # True
# print(Employee.is_valid_position("CEO"))      # False

# print(employee1.get_info())  # Alice is a Engineer.
# print(employee2.get_info())  # Bob is a Manager.
# print(employee3.get_info())  # Charlie is a CEO.



# class Student:

#     st_count = 0
#     total_gpa = 0.0

#     def __init__(self, name, gpa):
#         self.name = name
#         self.gpa = gpa
#         Student.st_count += 1
#         Student.total_gpa += gpa

#     def get_info(self):
#         return f"{self.name} {self.gpa}"

#     @classmethod
#     def get_count(cls):
#         return f"Total number of students: {cls.st_count}"

#     @classmethod
#     def get_avg_gpa(cls):
#         if cls.st_count == 0:
#             return f"Average gpa : 0"
#         else:
#             return f"Average gpa : {cls.total_gpa / cls.st_count:.2f}"

# print(Student.get_count())  # Total number of students: 0
# print(Student.get_avg_gpa())  # Average gpa : 0

# student1 = Student("Sarosha", 3.5)
# student2 = Student("Rashmika", 3.8)
# student3 = Student("John", 3.2)

# print(Student.get_count())  # Total number of students: 3
# print(Student.get_avg_gpa())  # Average gpa : 3.5



#Magic methods
#Magic methods, also known as dunder methods (short for "double underscore"), are special methods in Python that allow you to define the behavior of your objects for built-in operations. They are called "magic" because they enable you to customize how your objects interact with Python's built-in functions and operators. Magic methods are identified by their double underscores before and after the method name (e.g., __init__, __str__, __add__).

# class Book:

#     def __init__ (self, title,author,num_pages):
#         self.title = title
#         self.author = author
#         self.num_pages = num_pages

#     def __str__(self):
#         return f"'{self.title}' by {self.author}"

#     def __eq__(self, other):
#         return self.title == other.title  and self.author == other.author

#     def __lt__(self,other):
#         return self.num_pages < other.num_pages

#     def __gt__(self, other):
#         return self.num_pages > other.num_pages

#     def __add__(self, other):
#         return self.num_pages + other.num_pages

#     def __contains__(self, word):
#         return word in self.title or word in self.author

#     def __getitem__(self, key):
#         if key == "title":
#             return self.title
#         elif key == "author":
#             return self.author
#         elif key == "num_pages":
#             return self.num_pages
#         else:
#             return f"Key not found"

# book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", 180)
# book2 = Book("Harry Potter and The Sorcerer's Stone", "J.K. Rowling", 309)
# book3 = Book("Harry Potter and The Sorcerer's Stone", "J.K. Rowling", 309)
# book4 = Book("Harry Potter and The Prisoner of Azkaban", "J.K. Rowling", 435)
# book5 = Book("To Kill a Mockingbird", "Harper Lee", 281)



# #print(book1)  # <__main__.Book object at 0x...>
# #print(book2)  # <__main__.Book object at 0x...>
# #print(book3)  # <__main__.Book object at 0x...>

# print(book1)  # 'The Great Gatsby' by F. Scott Fitzgerald
# print(book2)  # 'Harry Potter and The Sorcerer's Stone' by J.K. Rowling
# print(book3)  # 'Harry Potter and The Sorcerer's Stone' by J.K. Rowling
# print(book4)  # 'Harry Potter and The Prisoner of Azkaban' by J.K. Rowling
# print(book5)  # 'To Kill a Mockingbird' by Harper Lee

# print(book1 == book2)  # False
# print(book2 == book4)  # False
# print(book3 == book2)  # True

# print(book2 < book4)  # True
# print(book1 > book5)  # False
# print(book2 + book4)  # 744

# print("Lion" in book3)  # False
# print("Mockingbird" in book5)  # True

# print(book1['title'])  # Error: 'Book' object is not subscriptable
# print(book1['title'])
# print(book2['audio']) # Error: KeyError: 'Key not found'
# print(book3['author'])
# print(book5['num_pages'])


#@property decorator
#The @property decorator in Python is used to define a method as a property of a class. It allows you to access the method like an attribute, without needing to call it with parentheses. This is useful for creating read-only attributes or for adding logic when getting or setting an attribute's value.

# class Rectangle:
#     def __init__(self,width,height):
#         self._width = width
#         self._height = height

#     @property
#     def width(self):
#         return self._width

#     @property
#     def height(self):
#         return self._height

#     @width.setter
#     def width(self,new_width):
#         self._width = new_width

#     @height.setter
#     def height(self,new_height):
#         self._height = new_height

#     @width.deleter
#     def width(self):
#         self._width = 0

#     @height.deleter
#     def height(self):
#         self._height = 0


# rectangle = Rectangle(10,5)

# print(rectangle.width)  # 10
# print(rectangle.height)  # 5

# rectangle.width = 20
# rectangle.height = 10

# print(rectangle.width)  # 20
# print(rectangle.height)  # 10

# del rectangle.width
# del rectangle.height

# print(rectangle.width)  # 0
# print(rectangle.height)  # 0



#Decorator 

# def add_sprinkles(func):
#     def wrapper():
#         func()
#     return wrapper

# def get_ice_cream():
#     print("Here is your ice - cream")

# get_ice_cream()




# def add_sprinkles(func):
#     def wrapper():
#         print("You add sprinkles")
#         func()
#     return wrapper

# @add_sprinkles # decorator function
# def get_ice_cream():
#     print("Here is your ice - cream")

# get_ice_cream()




# def add_sprinkles(func):
#         print("You add sprinkles")
#         func()

# @add_sprinkles # decorator function
# def get_ice_cream():
#     print("Here is your ice - cream")





# def add_sprinkles(func):
#     def wrapper():
#         print("You add sprinkles")
#         func()
#     return wrapper

# def add_fudge(func):
#     def wrapper():
#         print("You add fudge")
#         func();
#     return wrapper

# @add_sprinkles # decorator function
# @add_fudge
# def get_ice_cream():
#     print("Here is your ice - cream")

# get_ice_cream()





# def add_sprinkles(func):
#     def wrapper(*args,**kwargs):
#         print("You add sprinkles")
#         func(*args,**kwargs)
#     return wrapper

# def add_fudge(func):
#     def wrapper(*args,**kwargs):
#         print("You add fudge")
#         func(*args,**kwargs);
#     return wrapper

# @add_sprinkles # decorator function
# @add_fudge
# def get_ice_cream(flavour):
#     print(f"Here is your {flavour} ice - cream")

# get_ice_cream("vanila")





# def add_sprinkles(func):
#     def wrapper(*args, **kwargs):
#         print("You add sprinkles")
#         func(*args, **kwargs)        # return naha
#     return wrapper

# @add_sprinkles
# def get_ice_cream(flavour):
#     return f"{flavour} ice cream"

# result = get_ice_cream("vanila")
# print(result)


# ----output------
# You add sprinkles
# None


# from functools import wraps

# def add_sprinkles(func):
#     @wraps(func)  # original function eke nama thiyagannawa
#     def wrapper(*args, **kwargs):
#         print("You add sprinkles")
#         return func(*args, **kwargs)
#     return wrapper

# @add_sprinkles
# def get_ice_cream(flavour):
#     return f"{flavour} ice cream"

# result = get_ice_cream("vanila")
# print(result) -> You add sprinkles , vanila ice cream




# Exception handling 


# try:
#     number = int(input("Enter a number : "))
#     print(1/number)
# except ZeroDivisionError:
#     print("You can't devide by zero idiot!")
# except ValueError:
#     print("Please enter only numbers!")
# except Exception:
#     print("Something went wrong!")
# finally:
#     print("Do some cleanup here")



# Python file detection

# import os #-> operating system

# file_path = "C:\\AA iCET Projects\\Python Programming\\Test"

# if os.path.exists(file_path):
#     print(f"The location '{file_path}' exists.")
#     if os.path.isfile(file_path):
#         print("This is a file")
#     elif os.path.isdir(file_path):
#         print("this is a folder")
# else:
#     print("That file doesn't exist")


#Python writing files (.txt, .json, .csv)

# txt_data = "I like programming"

# file_path = "output.txt"

# with -> with is a statement . its used to  wrap a block of code execute.if we open a file , the with statement will also close that file when we done with it. So , we dont need to manually close.

# open(file_path, "w") -> The open function will return file object . first parameter  is file path. second parameter is mode.
# w -> write
# x -> write (if the file does not exist. if it already does exist, we will receive an error)
# a -> append 
# r -> read
# as ... ->  to give a name to file object


# with open(file_path, "w") as file:
#     file.write(txt_data)
#     print(f"txt file '{file_path}' was created")

# employees = ["Eugene", "Squidward" , "Spongebob" , "Patrick"]
# file_path = "C:\\AA iCET Projects\\Python Programming\\Test\\output.txt" 

# try:
#     with open (file_path,"a") as file:
#         for employee in employees:
#             file.write(employee+" ")
#         print(f"txt file '{file_path}' was created")
# except FileExistsError:
#     print(FileExistsError)



# JSON file

# import json

# employee = {
#     "name" : "Spongebob",
#     "age" : 30,
#     "job" : "cook"
# } 
# file_path = "C:\\AA iCET Projects\\Python Programming\\Test\\output.json" 

# try:
#     with open (file_path,"w") as file:
#         json.dump(employee, file, indent=4)
#         print(f"json file '{file_path}' was created")
# except FileExistsError:
#     print(FileExistsError)


# CSV file  

# import json
# import csv

# employees = [["Name","Age","Job"],
#              ["Spongebob", 30, "Cook"],
#              ["Patrick", 37, "Unemployed"],
#              ["Sandy", 27 , "Scientist"]]

# file_path = "C:\\AA iCET Projects\\Python Programming\\Test\\output.csv" 

# try:
#     with open (file_path,"w",newline="") as file:
#         writer = csv.writer(file)
#         for row in employees:
#             writer.writerow(row)
#         print(f"csv file '{file_path}' was created")
# except FileExistsError:
#     print(FileExistsError)


#Python reading files (.txt, .json , .csv)

# file_path = "C:\\AA iCET Projects\\Python Programming\\Test\\output.txt"

# try:
#     with open(file_path, "r") as file:
#         content = file.read()
#         print(content)
# except FileNotFoundError:
#     print(FileNotFoundError)
# except PermissionError:
#     print("You do not have permission to read that file")

#JSON

# import json

# file_path = "C:\\AA iCET Projects\\Python Programming\\Test\\output.json"

# try:
#     with open(file_path, "r") as file:
#         content = json.load(file)
#         print(content)
# except FileNotFoundError:
#     print(FileNotFoundError)
# except PermissionError:
#     print("You do not have permission to read that file")

# import json

# file_path = "C:\\AA iCET Projects\\Python Programming\\Test\\output.json"

# try:
#     with open(file_path, "r") as file:
#         content = json.load(file)
#         print(content["name"]) -> Spongbob
# except FileNotFoundError:
#     print(FileNotFoundError)
# except PermissionError:
#     print("You do not have permission to read that file")


# import json

# file_path = "C:\\AA iCET Projects\\Python Programming\\Test\\output.json"

# try:
#     with open(file_path, "r") as file:
#         content = json.load(file)
#         print(content["age"]) -> 30
# except FileNotFoundError:
#     print(FileNotFoundError)
# except PermissionError:
#     print("You do not have permission to read that file")

# import csv

# file_path = "C:\\AA iCET Projects\\Python Programming\\Test\\output.csv"

# try:
#     with open(file_path, "r") as file:
#         content = csv.reader(file)
#         print(content) -> <_csv.reader object at 0x0000025EB171A680>
# except FileNotFoundError:
#     print(FileNotFoundError)
# except PermissionError:
#     print("You do not have permission to read that file") 

# import csv

# file_path = "C:\\AA iCET Projects\\Python Programming\\Test\\output.csv"

# try:
#     with open(file_path, "r") as file:
#         content = csv.reader(file)
#         for line in content:
#             print(line) 
# except FileNotFoundError:
#     print(FileNotFoundError)
# except PermissionError:
#     print("You do not have permission to read that file") 


# import csv

# file_path = "C:\\AA iCET Projects\\Python Programming\\Test\\output.csv"

# try:
#     with open(file_path, "r") as file:
#         content = csv.reader(file)
#         for line in content:
#             print(line[0])  -> specify the line 
# except FileNotFoundError:
#     print(FileNotFoundError)
# except PermissionError:
#     print("You do not have permission to read that file") 