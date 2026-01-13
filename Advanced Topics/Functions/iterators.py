# ---------------------------------------------
#   Python Iterators & Iterables — Complete Guide
# ---------------------------------------------

# Iterables:
# Any object that can return an iterator.
# Examples: List, Tuple, Dict, Set, String, and any object with __iter__()

# Iterators:
# Objects with __iter__() and __next__(). They return values one at a time.
# We can also create our own iterator classes.


# ---------------------------------------------
# Built-in Iterable Example
# ---------------------------------------------
for i in [1, 2, 3]:  # Python internally executes iter([1, 2, 3])
    print(i)


# ---------------------------------------------
# Manual Iterator Example
# ---------------------------------------------
a = iter([1, 2, 3])  # Convert iterable → iterator

print(next(a))  # 1
print(next(a))  # 2
# next(a) would give 3
# next(a) again would raise StopIteration


# ---------------------------------------------
# Custom Iterator Class
# ---------------------------------------------
class Counter:
    def __init__(self, limit):
        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < self.limit:
            self.current += 1
            return self.current
        else:
            raise StopIteration


# ---------------------------------------------
# Using Custom Iterator
# ---------------------------------------------
c = Counter(3)

for i in c:
    print(i)     # Output: 1, 2, 3
