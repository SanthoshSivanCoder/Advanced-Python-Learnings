import os

# exist
os.path.exists("data.txt")
# mkdir
os.mkdir("new-folder")
# rename
os.rename()
# remove
os.remove()
# list dirs
os.listdir()


# Advanced Form of OS Module: pathlib
from pathlib import Path

p = Path("data.txt")
p.exists()
p.read_text()
p.write_text("Hello")