# Abstraction means hiding the internal implementations 
# Whereas, Encapsulation means hinding the internal details of a class

# It helps to reduce the complexity and increasing reusability
# Commonly say, abstraction is just to hide the complexity

# Like if you are coding any big production code, then you should group some complexity as a single entity.
# Python doesn’t have strict interfaces like Java, but we achieve abstraction using Abstract Base Classes (ABC) from the abc module.

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car started")
    
    def stop(self):
        print("Car stopped")
    
v1 = Car()
v1.start()
v1.stop()

# Vehicle is abstract class → can’t be instantiated directly.
# start() and stop() are abstract methods → must be implemented in subclasses.

# Security – hides unnecessary implementation details.
# Flexibility – code is easier to extend (e.g., you can add new vehicles).
# Standardization – ensures subclasses follow the same structure.

def drive(vehicle: Vehicle):
    vehicle.start()
    print("Driving...")
    vehicle.stop()