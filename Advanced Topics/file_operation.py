# What is a File ?
# A file is a named location on disk used to store data permanently.

# In Python, files are used to:
# - Read data from disk
# - Write data to disk
# - Store logs

# There are several types of files ( .txt, .csv, .json, .log and also binary files )
# In Python, the standard way to open a file:

file = open("data.txt", "r")

# open("file_name", mode)
# There are different types of modes in python like:

# File Modes:
# r - Read
# w - Write
# a - Append
# x - Create new file if the file is not exist or error 
# r+ - Read + Write
# w+ - Write + Read
# t - Text mode
# b - Binary mode

# In python, for closing the file, we have to use the following things like:
file = open("data.txt", "r")
content = file.read()
print(content)
file.close()

# Read Line by Line
file = open("data.txt", "r")
print(file.readlines())
print(file.readline())
print(file.readline())
file.close()

# Best & Efficient Approach to Solve This Problem
with open("data.txt") as f: # opening a file
    for line in f:          # read one by one 
        print(line.strip()) # print the stream

# Append
with open("data.txt", "a") as f:
    f.write("data")

# File Pointer & Seek Operation
# There are two different methods like seek(). 
# Seek: Used to reset the position of the file.
# Tell: Used to tell the current position.
file = open("data.txt", "r")
file.seek(5)
print(file.read())
print(file.tell())

# Complete Exceptions:
try:
    with open("data.txt", "r") as file:
        print(file.read())
except Exception as e:
    print("Error:", e)

# CSV
import csv

with open("data.csv", newline="") as f:
    reader = csv.reader(f)

with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "age"])
    writer.writerow(["Alex", 25])
    f.flush() # force write to the disk

# JSON
import json

with open("data.json") as f:
    data = json.load(f)

data = {
    "name": "Alex",
    "age": 25
}

# Write JSON
with open("data.json", "w") as f:
    data = json.dump(data, f, index=4)