# defaultdict in Python
# ----------------------
# A subclass of dict that automatically initializes missing keys
# with a default value (instead of raising KeyError).

from collections import defaultdict

# Example 1: Using int → default value = 0
count = defaultdict(int)
count["a"] += 1
count["b"] += 3
print(count)  # {'a': 1, 'b': 3}

# Example 2: Using list → auto-create empty lists
fruits = defaultdict(list)
fruits["basket"].append("apple")
fruits["basket"].append("banana")
print(fruits)  # {'basket': ['apple', 'banana']}

# Example 3: Using custom function
def default_value():
    return "Not Present"

d = defaultdict(default_value)
print(d["missing"])  # "Not Present"

# Example 4: Group words by first letter (concise version)
words = ["apple", "banana", "apricot", "blueberry", "cherry"]
grouped = defaultdict(list)

for word in words:
    grouped[word[0]].append(word)

print(grouped)  
# {'a': ['apple', 'apricot'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}

"""
✅ Common Use Cases:
- Counting / grouping items (like Counter, but more flexible)
- Building adjacency lists (graphs, trees, networks)
- Categorizing / organizing data
"""
