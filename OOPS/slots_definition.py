# Normally, Python stores attributes in a (__dict__) (flexible but memory-heavy)
# With __slots__, we can able to restrict what attributes can exist -> less memory, faster access

class Book:
    __slots__ = ['title', 'pages']
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages
    
b = Book("Python", 200)
#b.author = "santhoshsivan" while using slots, it will not store the values in dict
