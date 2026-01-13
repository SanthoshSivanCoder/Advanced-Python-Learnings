# Every class in python is created by a metaclass 
# You can override how classes themselves are built

# Normal class creation
class A: pass
print(type(A))     # <class 'type'>  (metaclass is 'type')

class MyMeta(type):
    def __new__(cls, name, bases, dct):
        print(f"Creating class {name}")
        return super().__new__(cls, name, bases, dct)

class Book(metaclass=MyMeta):
    pass

# When Book is defined → “Creating class Book” is printed.
# Useful for enforcing rules (e.g., Django ORM models use metaclasses).

# Metaclasses -> class -> objects
# Metaclasses are a bit "advanced magic" in Python
# They are actually useful in the real world.

# So, when you want to control or customize how classes are created, you use metaclasses.

class MustHaveSave(type):
    def __new__(cls, name, bases, dct):
        if "save" not in dct:
            raise TypeError(f"Class {name} must define 'save' method")
        return super().__new__(cls, name, bases, dct)

class InvalidClass(metaclass=MustHaveSave):
    def save(self):
        pass