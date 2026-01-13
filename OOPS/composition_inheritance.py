# Very simple concept to learn and understand

# Aggregation ( Is-A Relationship ) -> An another name for Inheritance

# Composition ( Has-A Relationship ) -> A class contains objects of another class and delegates work to them
# Example: Car can have Engine

# Inheritance (Is-a relationship )
class Vehicle:
    def start(self):
        print("Engine started")
    
class Car(Vehicle):
    def drive(self):
        print("Car is driving")

car = Car()
car.start()
car.drive()

# Composition ( Has-a relationship )
# A class contains objects of another class

class Engine:
    def start(self):
        print("Engine started")

class Car:
    def __init__(self):
        self.engine = Engine()   # Composition

    def drive(self):
        self.engine.start()
        print("Car is driving")

car = Car()
car.drive()

# Pros vs Cons
# Pros: More flexible, loosely couple, easier to change parts.
# Cons: Slightly more boilerplate than inheritance.

# Feature	Inheritance (Is-a)	Composition (Has-a)
# Relationship	Is-a (Dog is an Animal)	Has-a (Car has an Engine)
# Reusability	Reuses parent’s logic	Reuses another object’s logic
# Coupling	Tightly coupled	Loosely coupled
# Flexibility	Harder to change	Easier to swap/modify
# Use case	When subclass truly is a specialized version of the parent	When you just want to use another class’s functionality

# Rule of thumb:
# Prefer composition over inheritance when possible (Python community follows this strongly).
# Use inheritance only when there’s a clear “is-a” relationship.
