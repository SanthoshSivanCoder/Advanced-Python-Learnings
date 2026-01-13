# There are three different types of class-level methods in python
# 1. Class Method @classmethod
# 2. Static Method @staticmethod
# 3. Instance Method

class TestBlock:
    # Class variable (shared across all instances)
    name = "test"

    # Instance Method (works on the individual object)
    def set_name(self, name):
        self.name = name   # creates/updates instance variable

    # Class Method (works on the class itself)
    @classmethod
    def change_name(cls, name):
        cls.name = name   # changes class variable

    # Static Method (utility function, doesn't touch class or instance state)
    @staticmethod
    def greet():
        print("Hello from Static Method!")


# --- Demo Starts ---
# Create two objects from the class blueprint
t = TestBlock()
s = TestBlock()

# Setting instance variables (different for each object)
t.set_name("santhoshsivan")
s.set_name("sivan")

print("Instance variable values:")
print("t.name:", t.name)   # "santhoshsivan"
print("s.name:", s.name)   # "sivan"
print("Class variable:", TestBlock.name)  # still "test"

print("-" * 40)

# Call static method
TestBlock.greet()

print("-" * 40)

# Change the CLASS variable using class method
t.change_name("mama")

print("After changing class variable using classmethod:")
print("t.name:", t.name)        # still "santhoshsivan" (instance var not affected)
print("s.name:", s.name)        # still "sivan"
print("Class variable:", TestBlock.name)  # "mama"


# If you assign to cls.name or ClassName.name → class variable is changed (shared by all objects).
# I think you know the functions of static and instance well
# but class variable is extensive way of chagening the values of the class variable
# Don't need to put the exact name of the class

# So, the need for @classmethod is flexibility + subclass support.
# Direct ClassName.var = value is fine for simple cases, but class methods scale much better in real-world OOP designs.