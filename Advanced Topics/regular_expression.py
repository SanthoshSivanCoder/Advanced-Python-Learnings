# A regular expression is a universal way to match data in text processing, used to search, match, extract, replate or validate text.

# Examples:
# Email validation
# Log parsing
# Data cleaning

import re

# re.search() - find first match
text = "My phone number is 9876543210 1234567890"
match = re.search(r"\d{10}", text)
print(match.group())

# re.findall() - find all the matches
match = re.findall(r'\d{10}', text)
print(match)

# re.sub() - replace the matched one
text = "My number is 12345"
print(re.sub(r"\d+", "***", text))

# split the item based on the input and pattern
re.split(r"[ ,]", "apple, banana orange")

# Regular Expression Hints
# "\d" = only digits
# "\D" = for all the non-digits
# "\s" = for spaces
# "\S" = all words without any spaces.
# "\w" = all words
# "\W" = all non-words
# Lowercase = include, Uppercase = exclude

# Flags:
# re.IGNORECASE  # case-insensitive
# re.MULTILINE
# re.DOTALL

# Compile Regex
pattern = re.compile(r"\d{10}")
pattern.findall(text)

# The primary purpose of raw strings (like r'...') 
# Regular Expression Grouping Concepts:

text = "My name is John Doe."
pattern = r"My name is (\w+) (\w+)\."
match = re.search(pattern, text)
if match:
    print(f"Full match: {match.group(0)}")        # Output: My name is John Doe.
    print(f"First name: {match.group(1)}")

