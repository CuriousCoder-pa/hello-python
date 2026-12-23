# Python program to count words

#!/usr/bin/env/phython3
"""Print the most common words in a text file."""


import argparse
import re
import sys
from collections import Counter

# Common words to exclude
STOP_WORDS = {
    "the", "and", "is", "a", "an",
    "of", "to", "in", "it", "for",
    "on", "with", "that", "this",
    "are", "was", "be", "as"
}

# Set up command-line arguments
def parse_arguments():

    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Find the most common words in a text file."
    )

    parser.add_argument(
        "file_path",
     help="Path to the text file"
    )

    parser.add_argument(
        "-n", "--number",
        type=int,
        default=10,
        help="Number of common words to display (default: 10)"
    )

    parser.add_argument(
        "--exclude",
        nargs="*",
        default=[],
        help="Additional words to exclude"
    )

    args = parser.parse_args()

# Validate number
    if args.number <=0:
        parser.error("Number must be greater than zero")

    return args

def read_file(file_path):
    """Read the contents of a text file"""

    try:
        with open(file_path, "r",  encoding="utf-8") as file:
            return file.read()

    except OSError as err:
        raise SystemExit(f"Could not read file: {err}") 


def count_words(text, stop_words):
    """Extract and count words, excluding stop words."""

    words = re.findall(r"[a-z]+(?:'[a-z]+)*", text.lower())

    filtered_words = [
        word for word in words
        if word not in stop_words
    ]


    return Counter(filtered_words), len(filtered_words)


def main():
    """Run the word_count program."""
    args = parse_arguments()

    # Combine default and user-supplied stop sords
    stop_words = STOP_WORDS | {
        word.lower() for word in args.exclude
    }

    # Read file
    text = read_file(args.file_path)

    # Count words
    word_counts, total_words = count_words(text, stop_words)

    # Display results
    print(f"\nTop {args.number} most common words:\n")


    for word, count in word_counts.most_common(args.number):
         print(f"{word}: {count}")

    print(f"\nTotal words analyzed: {total_words}")


if __name__ == "__main__":
    main()




