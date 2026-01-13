# Person class
# Demonstration with @property

class Person:
    def __init__(self, age):
        self._age = age
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, current_age):
        self._age = current_age

p = Person(25)
print(p.age) # Not like p.age(), by default it works like age() getter method

p.age = 50
print(p.age)
