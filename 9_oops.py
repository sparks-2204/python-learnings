# Object - Bundle of related attributes(variables) and methods(functions)
# Class -- Blueprint used to design the structure and layout of the object

class SampleCar:
    def __init__(self, model, year, color, for_sale):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale
        
    def drive(self):
        print(f"You drive the {self.model} car")
        
    def stop(self):
        print(f"You stop the {self.model} car")
        
# Class variables -- shared among all instances of the class, defined outside a constructor, all you to share data among all obj 
# created from that class

class SampleStudent:
    
    graduating_year = 2026
    num_students = 0
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
        SampleStudent.num_students += 1
        
    def total_students(self):
        print(f"Class {SampleStudent.graduating_year} has a strength of {SampleStudent.num_students}")
        
ss1 = SampleStudent("Hi", 21)
ss1.total_students()

# Inheritance -- allows a class to inherit attributes and methods from another class, helps with code reusability and extensibility

class SampleAnimal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True
    def eat(self):
        print(f"{self.name} is eating")
        
        
class SampleDog(SampleAnimal):
    def bark(self):
        print(f"{self.name} is barking")
        
# In multiple inheritance, if same name method is in 2 classes then which method to execute lies in hands of .mro() -- Method Resoultion Order

# Abstract Class - a class that cannot be instantiated on its own. Meant to be subclassed. They can contain abstract methods
# which are declared but have no implementation
# Abstract Classes benefits -- prevents instantiation of the class itself, requires children to use inherited abstract methods

from abc import ABC, abstractmethod # Abstract Base Class

class SampleVehicle(ABC):
    @abstractmethod
    def go(self):
        ...
    @abstractmethod
    def stop(self):
        ...
        
class SampleAbstractCar(SampleVehicle):
    def go(self):
        return "You drive the car"
    def stop(self):
        return "You stop the car"
    
    
# super() - function used in child class to call methods from a superclass, allows to extend functionality of inherited methods

class SampleShape:
    def __init__(self, color, is_filled):
        self.color = color
        self.is_filled = is_filled
        
class SampleCircle(SampleShape):
    def __init__(self, color, is_filled, radius):
        super().__init__(color, is_filled)
        self.radius = radius
        
# Polymorphism -- many forms 2 ways to achieve -- Inheritance , Duck Typing

class SampleShape2(ABC):
    @abstractmethod
    def area(self):
        pass
    
class Circle(SampleShape2):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        from math import pi
        return pi * self.radius * self.radius
    

# Aggregation -- represents a relationship where one object(whole) contains references to one or more independent objects "Has a" relation
class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
    def add_book(self, book):
        self.books.append(book)
    def list_books(self):
        return [f"{book.title} by {book.author}" for book in self.books]
        
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    
    
# Composition -- Composed object directly owns itws components, which cannot exist independently "owns - a" relationship
class Engine:
    def __init__(self, horse_power):
        self.horse_power = horse_power

class Wheel:
    def __init__(self, size):
        self.size = size
        
class SampleCar2:
    def __init__(self, make, model, horse_power, wheel_size):
        self.make = make
        self.model = model
        self.engine = Engine(horse_power)
        self.wheel = Wheel(wheel_size)
        
        
# Composition example
class SampleEngine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def start(self):
        print(f"Engine with {self.horsepower}hp started!")

class SCar2:
    def __init__(self, horsepower):
        # Car CREATES the engine itself — strong ownership
        self.engine = SampleEngine(horsepower)

    def start(self):
        self.engine.start()
        
# Aggregation Example
class Player:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Player({self.name})"

class Team:
    def __init__(self, team_name):
        self.team_name = team_name
        self.players = []   # Team doesn't create players

    def add_player(self, player):   # Player is passed in from outside
        self.players.append(player)

    def show(self):
        print(f"{self.team_name}: {self.players}")
        
        
'''
    Nested Classes -- class defined within another class
    allows to logically group classes that are closely related
    encapsulates private details that aren't relavant outside of outer class
    keeps namespace clean, reduce possibility of naming conflicts
    
'''

class Company:
    class Employee:
        def __init__(self, name, position):
            self.name = name
            self.position = position
        
        def get_details(self):
            return f"{self.name}, working as a {self.position}"
        
    def __init__(self, company_name):
        self.company_name = company_name
        self.employees = []
    
    def add_employee(self, name, position):
        new_employee = self.Employee(name, position)
        self.employees.append(new_employee)
        
    def list_employees(self):
        return [employee.get_details() for employee in self.employees]
    
    
'''
    Static methods -- methods that belong to the class rather than any object from that class
    usually used for general utility functions
    
    instance methods -- best for operations on instances of the class
    static methods -- best for utility functions that do not need access to the class data
'''

class Employee:
    def __init__(self, name, position):
        self.name = name
        self.position = position
        
    def get_info(self):
        return f"{self.name}, working as a {self.position}"
    
    @staticmethod
    def is_valid_position(position):
        valid_positions = ["Manager", "Cashier", "Cook", "Janitor"]
        return position in valid_positions
    
print(Employee.is_valid_position("HR")) # no need of object to acceess this function -- can work freely despite of that

'''
    Class methods -- allow operations related to the class itself
    takes cls as the first parameter, representing the class itself
'''

class Student:
    count = 0
    total_gpa = 0
    
    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        Student.total_gpa += gpa
        Student.count += 1
    
    def get_info(self):
        return f"{self.name} has {self.gpa} gpa"
    
    @classmethod
    def get_count(cls):
        return f"Total Number of students: {cls.count}"
        
    @classmethod
    def get_class_average(cls):
        if cls.count == 0:
            return "Average is 0 - No students in class"
        average = cls.total_gpa / cls.count
        return f"Average of the class is {average:.4f}"


'''
    Magic methods -- dunder / double underscore methods 
    automatically called by python built in operations
    allow developers to define/ customize behavior of the objects
'''

class SampleBook:
    def __init__(self, title, author, num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages
        
    def __str__(self):
        # Gives string representation of object - print(instance of book) -- for end users to understand better
        # __repr__ for developer representations -- complete unambiguity -- invoked when __str__ is not defined 
        return f"{self.title} by {self.author} has {self.num_pages} pages"
    
    def __eq__(self, other):
        # == behavior between objects
        return self.title == other.title and self.author == other.author and self.num_pages == other.num_pages
    
    def __lt__(self, other):
        # invoked for < sign -- less than
        return self.num_pages < other.num_pages

    def __gt__(self, other):
        # invoked for > sign -- greater than
        return self.num_pages > other.num_pages
    
    def __add__(self, other):
        # + operation
        return f"{self.num_pages + other.num_pages} pages in total"
    
    def __contains__(self, keyword):
        # for membership operators 
        return ((keyword in self.title) or (keyword in self.author))
    
    def __getitem__(self, key):
        # subscriptable -- book[keyValue]
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == self.num_pages:
            return self.num_pages
        else:
            return "Unknown key has been passed"


'''
    @property -- decorator used to define  a method as a property -- can be accessed like an attribute
    benefit -- add additional logic when read, write, delete attributes
    gives you getter, setter, deleter methods
'''

class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height # protected attribute convention
        
    @property
    def width(self):
        return f"{self._width:.1f} cm"
    
    @property
    def height(self):
        return f"{self._height:.1f} cm"
    
    @width.setter
    def width(self, new_width):
        if new_width > 0:
            self._width = new_width
        else:
            print("Width must be greater than 0")
            
    @height.setter
    def height(self, new_height):
        if new_height > 0:
            self._height = new_height
        else:
            print("Height must be greater than 0")
            
    @width.deleter
    def width(self):
        del self._width
        print("Width has been deleted")
        
    @height.deleter
    def height(self):
        del self._height
        print("Height has been deleted")


rectangle = Rectangle(5, 6)
rectangle.height = 8
print(rectangle.width)
print(rectangle.height)