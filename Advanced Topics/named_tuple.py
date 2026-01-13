# namedtuple example
"""
namedtuple → A lightweight alternative to classes.
- Assigns names to tuple elements (makes them self-explanatory).
- Immutable like tuples (values cannot be changed).
- More readable and lighter than a full class.
"""

from collections import namedtuple

# Define a Person structure
Person = namedtuple("Person", ["name", "age", "job"])

# Create instances
p1 = Person(name="Alice", age=25, job="Engineer")
p2 = Person("Bob", 30, "Designer")

# Access by field name
print(p1.name)   # Alice
print(p2.job)    # Designer

# Can still unpack like a tuple
name, age, job = p1
print(name, age, job)  # Alice 25 Engineer

"""
Use Cases:
- Struct-like data storage
- Returning multiple values from functions
- Making data clearer without writing a full class
"""