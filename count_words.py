# Python program to count words

import sys
from collections import Counter
import re

# Check for file path
if len(sys.argv) !=2:
    print("Usage: python word_count.py <file_path>")
    sys.exit(1)


file_path = sys.argv[1]

# Read file
try:
    with open(file_path, "r", encoding="utf-8") as file:
         text = file.read()
except FileNotFoundError:
    print(f"File not found: {file_path}")
    sys.exit(1)

# Extract and convert words to lowercase
words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

# Count
word_counts = Counter(words)

# Print the 10 words
print("\n10 Most Common Words:")
for word, count in word_counts.most_common(10):
    print(f"{word}: {count}")




