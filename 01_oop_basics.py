"""
PHASE 1: Object-Oriented Programming Fundamentals
Tutorial for learning OOP in Python with practical examples

Run this file to see all lessons in action!
"""

# ============================================================================
# 1. CLASSES AND OBJECTS
# ============================================================================

print("=" * 60)
print("LESSON 1: Classes and Objects")
print("=" * 60)

class Dog:
    """A simple Dog class to understand OOP basics"""
    
    # Class attribute (shared by all instances)
    species = "Canis familiaris"
    
    # Constructor - runs when you create an object
    def __init__(self, name, age):
        # Instance attributes (unique to each object)
        self.name = name
        self.age = age
    
    # Instance method
    def bark(self):
        return f"{self.name} says: Woof! Woof!"
    
    def get_age(self):
        return f"{self.name} is {self.age} years old"
    
    # Special method - runs when you print the object
    def __str__(self):
        return f"Dog(name={self.name}, age={self.age})"


# Creating objects (instances) of the Dog class
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

print(f"\nCreated two dogs:")
print(f"Dog 1: {dog1}")
print(f"Dog 2: {dog2}")

print(f"\nAccessing attributes:")
print(f"Dog 1 name: {dog1.name}")
print(f"Dog 2 name: {dog2.name}")

print(f"\nCalling methods:")
print(dog1.bark())
print(dog2.get_age())

print(f"\nClass attribute (same for all):")
print(f"Dog 1 species: {dog1.species}")
print(f"Dog 2 species: {dog2.species}")


# ============================================================================
# 2. INHERITANCE
# ============================================================================

print("\n" + "=" * 60)
print("LESSON 2: Inheritance")
print("=" * 60)

# Parent class
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return f"{self.name} makes a sound"


# Child class inherits from Animal
class Cat(Animal):
    """Cat inherits from Animal"""
    
    def speak(self):
        # Override the parent method
        return f"{self.name} says: Meow!"
    
    def scratch(self):
        return f"{self.name} is scratching the furniture"


class Bird(Animal):
    """Bird also inherits from Animal"""
    
    def speak(self):
        return f"{self.name} says: Tweet tweet!"
    
    def fly(self):
        return f"{self.name} is flying high!"


# Using inheritance
cat = Cat("Whiskers")
bird = Bird("Tweety")

print(f"\n{cat.speak()}")
print(cat.scratch())

print(f"\n{bird.speak()}")
print(bird.fly())


# ============================================================================
# 3. POLYMORPHISM
# ============================================================================

print("\n" + "=" * 60)
print("LESSON 3: Polymorphism")
print("=" * 60)

# Function that works with any animal
def animal_sound(animal):
    """Works with any object that has a speak() method"""
    print(animal.speak())


# Different objects, same method name = Polymorphism
animals = [Dog("Rex", 2), Cat("Mittens"), Bird("Chirpy")]

print("\nCalling speak() on different animals:")
for animal in animals:
    animal_sound(animal)


# ============================================================================
# 4. ENCAPSULATION (Privacy)
# ============================================================================

print("\n" + "=" * 60)
print("LESSON 4: Encapsulation & Privacy")
print("=" * 60)

class BankAccount:
    """Demonstrates encapsulation with private attributes"""
    
    def __init__(self, owner, balance):
        self.owner = owner
        # Private attribute (convention: start with _)
        self._balance = balance
    
    # Getter method
    def get_balance(self):
        return self._balance
    
    # Setter method with validation
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            return f"Deposited ${amount}. New balance: ${self._balance}"
        return "Invalid amount"
    
    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            return f"Withdrew ${amount}. New balance: ${self._balance}"
        return "Insufficient funds"


account = BankAccount("John", 1000)

print(f"\nOwner: {account.owner}")
print(f"Initial balance: ${account.get_balance()}")

print(account.deposit(500))
print(account.withdraw(200))
print(f"Final balance: ${account.get_balance()}")


# ============================================================================
# 5. DECORATORS & @PROPERTY
# ============================================================================

print("\n" + "=" * 60)
print("LESSON 5: @property Decorator")
print("=" * 60)

class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height
    
    # Using @property makes it look like an attribute, but it's a method
    @property
    def area(self):
        return self._width * self._height
    
    @property
    def perimeter(self):
        return 2 * (self._width + self._height)


rect = Rectangle(5, 10)

print(f"\nRectangle dimensions: {rect._width} x {rect._height}")
print(f"Area: {rect.area}")  # Looks like an attribute, but it's a method!
print(f"Perimeter: {rect.perimeter}")


# ============================================================================
# 6. PRACTICAL PROJECT: Student Management System
# ============================================================================

print("\n" + "=" * 60)
print("PROJECT: Student Management System")
print("=" * 60)

class Student:
    """Represents a student with grades"""
    
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []
    
    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.grades.append(grade)
            return f"Grade {grade} added for {self.name}"
        return "Invalid grade (must be 0-100)"
    
    @property
    def average_grade(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0
    
    def get_status(self):
        avg = self.average_grade
        if avg >= 80:
            return "Excellent"
        elif avg >= 60:
            return "Good"
        elif avg >= 40:
            return "Pass"
        else:
            return "Fail"
    
    def __str__(self):
        return f"{self.name} (ID: {self.student_id}) - Avg: {self.average_grade:.2f}"


# Using the Student class
students = [
    Student("Alice", "S001"),
    Student("Bob", "S002"),
    Student("Charlie", "S003")
]

# Adding grades
print("\nAdding grades...")
print(students[0].add_grade(85))
print(students[0].add_grade(90))
print(students[0].add_grade(88))

print(students[1].add_grade(75))
print(students[1].add_grade(78))

print(students[2].add_grade(92))
print(students[2].add_grade(95))
print(students[2].add_grade(89))

# Displaying student information
print("\nStudent Report:")
for student in students:
    print(f"\n{student}")
    print(f"Status: {student.get_status()}")
    print(f"Grades: {student.grades}")


# ============================================================================
# SUMMARY & KEY TAKEAWAYS
# ============================================================================

print("\n" + "=" * 60)
print("KEY TAKEAWAYS")
print("=" * 60)

summary = """
1. CLASSES: Blueprints for creating objects with attributes and methods
2. OBJECTS: Instances of a class with specific values
3. INHERITANCE: Child classes inherit from parent classes
4. POLYMORPHISM: Same method name, different implementations
5. ENCAPSULATION: Hide internal details using private attributes (_)
6. @property: Make methods look like attributes
7. __init__: Constructor that initializes objects
8. __str__: Controls how objects are printed

Next: Learn about error handling and decorators!
"""

print(summary)
