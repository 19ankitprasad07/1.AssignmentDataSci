"""

Q1. Explain Class and Object with respect to Object-Oriented Programming. Give a suitable example.
Class

A class is a blueprint or template for creating objects.
It defines attributes (variables) and methods (functions) that the objects will have.

Object

An object is a real-world instance of a class.
It has its own data and can use the class methods.


"""

#Example
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

# Creating objects
car1 = Car("Maruti", "Red")
car2 = Car("Tata", "Blue")

print(car1.brand, car1.color)

"""""
Here:

Car → Class

car1, car2 → Objects of that class
""""""


"""





"""
Q2. Name the four pillars of OOPs.

The four pillars of Object Oriented Programming (OOPs) are:

Encapsulation (binding data + methods together)

Abstraction (hiding internal details)

Inheritance (acquiring properties from another class)

Polymorphism (many forms — same function behaves differently)

"""


#Q3. Explain why the __init__() function is used. Give a suitable example.


"""

The __init__() function is a constructor in Python.
It runs automatically when an object is created.

Purpose of __init__():

initialize object variables

set initial values

prepare the object for use

Example:
"""

class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

s1 = Student("Ankit", 101)
print(s1.name, s1.roll)


# Output:

# Ankit 101


#Here, __init__() initializes name and roll for each object.

"""

self refers to the current object.

Why we use self?

To access object variables

To access object methods

To differentiate between instance variables and local variables

Python automatically passes the object as the first argument to instance methods
— self is used to receive that object.

Example:
"""

#Q4. Why self is used in OOPs?


class Demo:
    def show(self):
        print("This method belongs to:", self)

obj = Demo()
obj.show()


#self holds the reference to obj.


"""
Q5. What is inheritance? Give an example for each type of inheritance.
Inheritance

Inheritance is a mechanism in which one class (child class) acquires the properties and methods of another class (parent class).

Types of Inheritance with Example
1. Single Inheritance

One child class inherits from one parent class.

"""

class A:
    def showA(self):
        print("Class A")

class B(A):
    def showB(self):
        print("Class B")

#2. Multilevel Inheritance

#Child → Parent → Grandparent

class A:
    pass

class B(A):
    pass

class C(B):
    pass

#3. Multiple Inheritance

#Child inherits from multiple parent classes.

class A:
    pass

class B:
    pass

class C(A, B):
    pass

#4. Hierarchical Inheritance

#Multiple child classes inherit from the same parent.

class A:
    pass

class B(A):
    pass

class C(A):
    pass

#5. Hybrid Inheritance

#Combination of two or more types.

#Example: (Hierarchical + Multiple)

class A:
    pass

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass




