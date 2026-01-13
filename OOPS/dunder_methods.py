# Dunder Methods are just named as __magic__ methods in python represented as ( double underscores ) around the name of the variable that let's to customize the basic utils of the class 
# how your objects behave

# __str__: Human-readable string ( for print() )
# __repr__: Developer representation ( for debugging )
# __len__: Length (len(obj))
# __eq__: Equality (==)
# __add__: Addition (+)
# __getitem__: Indexing (obj[i])

class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages
    
    def __str__(self):
        return f"{self.title}"
    
    def __len__(self):
        return self.pages
    
    def __eq__(self, other):
        return self.pages == other.pages
        # self.page == other.pages ( check from one to another )
    
b1 = Book("Python Basics", 300)
b2 = Book("Advanced Python", 300)

print(str(b1))
print(len(b1))
print(b1 == b2)

# __add__(self, other) → +
# __sub__(self, other) → -
# __mul__(self, other) → *
# __truediv__(self, other) → /
# __floordiv__(self, other) → //
# __mod__(self, other) → %
# __pow__(self, other) → **
# __eq__(self, other) → ==
# __lt__(self, other) → <
# __gt__(self, other) → >

# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __mul__(self, factor):
#         return Point(self.x * factor, self.y * factor)

#     def __str__(self):
#         return f"({self.x}, {self.y})"

# p = Point(3, 4)
# print(p * 3)  # (9, 12)
