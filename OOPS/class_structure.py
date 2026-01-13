# class: the blueprint for creating objects.
# object: instance of a class. mostly relate to the real world entity
# attributes are the data members of the class vs methods are the function members of the class
# __init__: constructor of the class, it will run automatically whenever we invoke the object
# __<>__: used to make dunder methods

class Animal:
    def __init__(self, name):
        self.name = name
    
    def set_sound_type(self, sound_type):
        self.sound_type = sound_type
    
    def get_sound_type(self):
        if self.sound_type:
            return self.sound_type

animal = Animal("Dog")
animal.set_sound_type("Bark")
print(animal.get_sound_type())

# There are four pillars of Object Oriented Programming
# Namely
# 1. Encapsulation
# 2. Polymorphism
    # Compile time polymorphism
    # Run time polymorphism
# 3. Inheritance
# 4. Abstraction

# Constructor
    # Default Constructor:   def __init__(self, name, age)
    # Constructor with logic:    def __init__(self, name, balance=10)
    # Default Constructor values: def __init__(self, name="Unknown", 13)

# Key Difference
# Feature	Instance Attribute	Class Attribute
# Defined in	__init__ (via self)	Inside class (outside methods)
# Belongs to	Specific object	Whole class
# Storage	Stored in object’s __dict__	Stored in class’s __dict__
# Value	Can differ per object	Shared by all objects

"""
Core OOP Concepts ( Done )

Classes and Objects ( Done )

Defining a class (class keyword) ( Done )

Creating objects (instances) ( Done )

__init__ constructor ( Done )

Attributes & Methods ( Done )

Instance attributes ( Done )

Class attributes ( Done )

Instance methods 

Class methods (@classmethod) ( Done ) : way to change the value of the class variable which will reflact in all places

Static methods (@staticmethod) ( Done ) : utility functions

Encapsulation ( Done )

Public, Protected, Private (_var, __var) ( Done )

Getters & Setters (@property) ( Done )

Inheritance ( Done )

Single Inheritance ( Done )

Multiple Inheritance ( Done )

Multilevel Inheritance ( Done )

Method Resolution Order (MRO) ( Done )

Polymorphism ( Done )

Method Overriding ( Done )

Duck Typing ( Done )

Operator Overloading (__add__, __str__, etc.)

Abstraction

Abstract Base Classes (abc module)

Interfaces-like behavior

🔹 Advanced OOP Concepts

Special (Dunder) Methods ( Done )

__str__, __repr__, __len__, __eq__, etc. ( Done )

Customizing operators ( Done )

Dataclasses (Python 3.7+) ( Done )

@dataclass decorator ( Done )

Auto-generated __init__, __repr__, __eq__ ( Done )

Slots (__slots__) ( Done )

Memory optimization ( Done )

Restricting attributes

Metaclasses ( Done )

type ( Done )

Custom metaclasses ( Done )

Mixins ( Done )

Reusable class functionality ( Done )

Composition vs Inheritance ( Done )

"Has-a" vs "Is-a" relationship ( Done )

"""