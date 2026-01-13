from collections import Counter  

# Counter is a specialized dictionary for counting hashable objects

# Example 1: String
a = Counter("santhoshsivan")
print(a)  
# Output: Counter({'s': 3, 'a': 2, 'n': 2, 'h': 2, 't': 1, 'o': 1, 'i': 1, 'v': 1})

# Example 2: Numbers
nums = [1, 2, 3, 3, 3, 4, 4, 4, 4]
top3 = Counter(nums).most_common(3)
second = Counter(nums).most_common(1)

print(top3)    # Top 3 elements → [(4, 4), (3, 3), (1, 1)]
print(second)  # Most frequent element → [(4, 4)]

# ----------------------------------------------
# Key Features of Counter:
# ----------------------------------------------
# most_common(n) → returns top N elements with counts
# elements()    → expands back into iterable of items
# Supports +, -, &, | → set-like operations on counts
# update()      → add counts
# subtract()    → subtract counts
# Missing keys default to 0
