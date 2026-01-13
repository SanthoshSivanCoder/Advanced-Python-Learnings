# Dataclasses are introduced after Python 3.7+
# Which is similar to DTO in other prorgramming languages
# A shortcut for creating classes that mainly store data
# 
# Use @dataclass
from dataclasses import dataclass

@dataclass
class Book:
    title: str
    pages: int

b1 = Book("Python Basics", 300)
b2 = Book("Python Basics", 300)

print(b1)          # Book(title='Python Basics', pages=300)
print(b1 == b2)    # True

# __init__
# __repr__
# __eq__
# (and you can add more options like ordering, immutability with frozen=True)