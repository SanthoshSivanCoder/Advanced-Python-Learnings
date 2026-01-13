# Polymorphism - # means many forms

# There are two types of polymorphism
# method overloading
# method overriding

class A:
    def function1(self):
        pass

class B(A):
    def function1(self):
        super().function1()
        pass

# Here the same function can be used differently across classes
# While doing this, if you want to control the parent class methods
# Then, you can simply use the super().speak() 