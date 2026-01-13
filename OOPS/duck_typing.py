# In python, object type doesn't matter only behaviour

class Dog:
    def speak(self):
        print("Woof! Woof!")

class Cat:
    def speak(self):
        print("Meow! Meow!")

class Human:
    def speak(self):
        print("Hello!")

def make_it_speak(obj):
    obj.speak()   # No type checking, just call

# Testing
make_it_speak(Dog())    # Woof! Woof!
make_it_speak(Cat())    # Meow! Meow!
make_it_speak(Human())  # Hello!

# Why Duck Typing is Powerful?
# Flexible
# No need for strict class hierarchies
# You focus on behavior rather than types

# ✅ Method Overriding (Inheritance based Polymorphism)
# ✅ Duck Typing (Behavior based Polymorphism)


# In Duck Typing, this can be easily seen in dynamically typed programming languages
# Because we don't need to define the type of the variable
# Java like programming languages, which is not natively supported, but we can do with interface
