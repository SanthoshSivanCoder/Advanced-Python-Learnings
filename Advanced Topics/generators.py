# Generators => Function behave like iterators ( it can be used in a for loop )
#               Pauses a function, returns a value, then resumes
#               Uses 'yield' instead or 'return'
#               Iterate without loading everything into memory ( ex. reading large files )
#               return = Pouring bucket
#               yield = drip faucet


# One thing, you must understand before starting it:
# All iterators are used to all the efforts in their internal structure
# Whereas generators do this in efficiently instaed of storing the thinks, it simply pop the values and throw away one by one.

# 1. Custom Iterators
class Arnge:
    def __init__(self, start, end, steps=1):
        self.start = start
        self.end = end
        self.steps = steps
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.end:
            raise StopIteration
        
        value = self.current
        self.current += 1
        return value

for i in Arnge(1,10):
    print(i, end="\n")


###################################
# 2. Generators:

def gen(n):
    for i in range(n):
        yield i

for i in gen(5):
    print(i)

def gen():
    yield 1
    print("Hello")
    yield 2
    print("Hi")
    yield 3

for i in gen():
    print(i)

###################################
# 3. Generator Comprehensions

import sys

temp = (i for i in range(10))
print(sys.getsizeof(temp))
print(next(temp))

# Real world use case
# Reading large files line by line
# Streaming data (logs, sensors, APIs)
# Processing huge datasets
# Infinite sequences
# Data pipelines (ETL)

# Note: Focus is always on the current value, not past or future values
# Generators cannot be reused
# def read_file(path):
#     with open(path) as f:
#         for line in f:
#             yield line
