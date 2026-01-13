# Concurrency is a fancy topic in computer science world.
# Doing multiple jobs in overlapping time.

# In python, first understand the GIL
# GIL (Global Interpreter Lock) - This feature will lock the multi-threaded feature of python
# GIL: basically a mutex lock which will allows only ONE thread to execute Python bytecode at a 

# Even on:
# - 4 cores
# - 8 cores
# - 32 cores

# Only one python thread execures at once.
# Python threads are limited for CPU-bound tasks due to the GIL

# Why does Python have GIL?
# ✔ Memory management is simpler
# ✔ Faster single-thread performance
# ✔ Prevents race conditions in memory

# Impact of GIL
# 1. I/O-Bound - Good
# 2. CPU-Bound - Bad

# Example:
# - Downloading a file while handling user requests

import threading

# Characteristics

# ✔ Lightweight
# ✔ Shared memory
# ❌ Race conditions
# ❌ Limited by GIL (important!)

def task(args):
    print("Task running", args)

t1 = threading.Thread(target=task, args=[1])
t2 = threading.Thread(target=task, args=[2])

t2.start()
t1.start()

# Task running 2
# Task running 1

# When to use Threading

# I/O-bound tasks:
# Network calls
# File I/O
# API requests
# Waiting operations

## Move to multiprocessing

# What is Multiprocessing ?
# Multiple processes, each with its own Python interpreter and GIL.
# True parallelism
# Uses multiple CPU cores
# ❌ More memory
# ❌ Inter-process communication is costly
from multiprocessing import Process

if __name__ == "__main__":
    processes = []

    for i in range(10):
        p = Process(target=task, args=(i,))
        p.start()
        processes.append(p)

    for p in processes:
        p.join()

# When to use Multiprocessing
# CPU-bound tasks:
# Image processing
# Machine learning