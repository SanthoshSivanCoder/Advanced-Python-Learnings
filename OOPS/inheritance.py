# Inheritance: when a class (child/subclass) can reuse the attributes and methods of another class
# There are different types of inheritance
# Single Inheritance

# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"

# Child class - Parent(Child)
class Dog(Animal):
    def speak(self):   # overriding parent method
        return "Woof!"

# Child class - Parent(Child)
class Cat(Animal):
    def speak(self):
        return "Meow!"

# Multi-level Inheritance
class A1:
    pass

class B1(A1):
    pass

class C1(B1):
    pass
# A1 ( grandparent ) -> B1 ( parent ) -> C1 ( child )

# Multiple Inheritance
class P1:
    pass

class P2:
    pass

class C1(P1, P2):
    pass
# Two or many parents extended by one child

# Hierarchical Inheritance
class P1:
    pass

class H1(P1):
    pass

class H2(P1):
    pass

# Hybrid Inheritance
# Which is the blend of two diffferent inheritance methods.