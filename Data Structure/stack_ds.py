# What is a Stack?
# A Stack is a linear data structure that follows:
# LIFO - Last In, First Out

# Think of
# - Stack of plates
# - Undo operation
# - Function call stack

# Basic Rule
# Insert → TOP
# Remove → TOP
# Access → TOP only

# | Operation | Time |
# | --------- | ---- |
# | Push      | O(1) |
# | Pop       | O(1) |
# | Peek      | O(1) |
# | isEmpty   | O(1) |
# | Search    | O(n) |

# Stack implementation in python

# By normally using list
# append() and pop() methods
# by default pop() will remove the last element, 
# suppose if we specify any number then it will give the respective position value.
# ⚠️ pop(0) is O(n) (don’t use)

stack = []
stack.append(10)
stack.pop()

# By using LIFOQueue
from queue import LifoQueue # Thread Safe
stack = LifoQueue()
stack.put()
stack.get()