"""
count() → infinite counter (count(10, 2) → 10, 12, 14…).
cycle() → repeats values forever.
repeat() → repeats an element.
chain() → links multiple iterables like a single list.
islice() → slicing iterators (like list slicing but works lazily).
combinations, permutations, product → combinatorics.
groupby() → group elements by a key.
"""

from itertools import ( count, islice, cycle, 
                        repeat, chain, combinations, 
                        permutations, product, groupby )

# --- Infinite Iterators ---
# count → infinite counter
counter = count(10, 2)
print(list(islice(counter, 5)))

# cycle → repeats values forever
colors = ["red", "green", "blue"]
cycled = cycle(colors)
print(list(islice(cycled, 7)))
# ['red', 'green', 'blue', 'red', 'green', 'blue', 'red']

# repeat → repeats an element
print(list(repeat("Hi", 4)))
# ['Hi', 'Hi', 'Hi', 'Hi']


# --- Sequence Manipulation ---
# chain → links multiple iterables
a = [1, 2, 3]
b = ['x', 'y', 'z']
print(list(chain(a, b)))
# [1, 2, 3, 'x', 'y', 'z']

# islice → slicing iterators lazily
nums = range(100)  # large range
print(list(islice(nums, 10, 20, 2)))
# [10, 12, 14, 16, 18]


# --- Combinatorics ---
# combinations → order doesn’t matter
print(list(combinations([1, 2, 3], 2)))
# [(1, 2), (1, 3), (2, 3)]

# permutations → order matters
print(list(permutations([1, 2, 3], 2)))
# [(1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 2)]

# product → Cartesian product
print(list(product([1, 2], ['a', 'b'])))
# [(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]


# --- Grouping ---

# groupby → group numbers by odd/even
nums = [1, 1, 2, 2, 3, 4, 4, 5]
for key, group in groupby(nums, key=lambda x: x % 2):
    print(key, list(group))

# Output:
# 1 [1, 1]   → odd numbers
# 0 [2, 2]   → even numbers
# 1 [3]      → odd
# 0 [4, 4]   → even
# 1 [5]      → odd

# groupby → group words by first letter
words = ["apple", "apricot", "banana", "blueberry", "cherry"]
for key, group in groupby(sorted(words), key=lambda w: w[0]):
    print(key, list(group))

# Output:
# a ['apple', 'apricot']
# b ['banana', 'blueberry']
# c ['cherry']


# --- Summary ---
# count, cycle, repeat → infinite sequences
# chain, islice → sequence manipulation
# combinations, permutations, product → combinatorics
# groupby → categorizing elements by a function