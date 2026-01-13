# What is a Queue ?
# A Queue is a linear data structure that follows:
# FILO - First In, Last Out

# Think of
# Line at a ticket counter
# Print queue
# Task scheduling

# Basic Rule
# Enqueue ( Inserting )
# Dequeue ( Removing )

# | Operation | Time |
# | --------- | ---- |
# | Enqueue   | O(1) |
# | Dequeue   | O(1) |
# | Front     | O(1) |
# | Rear      | O(1) |
# | Search    | O(N) |

# 1. Queue implementation in python

# Using List [ Very Important to Understand Here ]
# Removing using pop(0): one of the worst process

q = []
q.pop(0) # O(n)

# 2. Circular Queue

# Idea
# Using modulo %
# Reuse empty spaces

# Time
# Enqueue -> O(1)
# Dequeue -> O(1)

# 3. Linked List Queue

# Structure
# 1. Front pointer
# 2. Rear pointer

# Time
# Enqueue → O(1)
# Dequeue → O(1)

# 4. Collections and Deque

# Double-ended queue
from collections import deque
q = deque()
q.append(10) # enqueue
q.appendleft(1)
q.popleft() # dequeue

# This is build using Double-Linked Blocks and Constant Time.

# 5. queue.Queue ( Thread-safe )
from queue import Queue
q = Queue()
q.put(10) # O(1)
q.get()

# Uses locks
# For multi-threading
# Not for DSA
