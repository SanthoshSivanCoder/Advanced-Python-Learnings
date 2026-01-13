# Deque (Double Ended Queue)
# ----------------------------------------
# Like a list, but optimized for fast O(1) 
# insertions and deletions at BOTH ends.

# Why deque?
# - In list: insert(0, x) or pop(0) is O(n) (slow) 
#   because elements must shift.
# - In deque: appendleft() and popleft() are O(1) (fast).
# - Internally: uses a doubly linked list of blocks.

from collections import deque

# initialize
dq = deque([10, 20, 30])

# add at both ends
dq.appendleft(5)   # [5, 10, 20, 30]
dq.append(40)      # [5, 10, 20, 30, 40]

# remove from both ends
print(dq.popleft())  # 5
print(dq.pop())      # 40
print(dq)            # deque([10, 20, 30])

# rotate:
# rotate(1)  → right shift by 1
# rotate(-k) → left shift by k
dq.rotate(1)
print(dq)  # deque([30, 10, 20])

dq.rotate(-2)
print(dq)  # deque([20, 30, 10])
