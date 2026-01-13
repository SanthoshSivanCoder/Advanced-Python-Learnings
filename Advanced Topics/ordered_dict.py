# Ordered dict is quite similar to normal dict
# But, the main difference between ordered dict vs normal dict
# which basically preserve insertion order.
# .move_to_end(key, last=True)
# .popitem(last=True)

# Important to remember:
# Nowadays, normal dict has the ability as the ordered_dict like ordering their elements
from collections import OrderedDict

# create ordered dict
od = OrderedDict()
od["a"] = 1
od["b"] = 2
od["c"] = 3

print("Original:", od)

# move b to end
od.move_to_end("b")
print("After move_to_end(b):", od)

# move c to front
od.move_to_end("c", last=False)
print("After move_to_end(c, last=False):", od)

# pop from end
print("Popped from end:", od.popitem())

# pop from start
print("Popped from start:", od.popitem(last=False))

"""
Good for LRU cache, priority tasks, or when you need order-sensitive pops/moves
"""