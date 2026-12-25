#!/usr/bin/env python3
"""Print the most common words in a text file."""

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass

# Common words to exclude
STOP_WORDS = {
    "the",
    "and",
    "is",
    "a",
    "an",
    "of",
    "to",
    "in",
    "it",
    "for",
    "on",
    "with",
    "that",
    "this",
    "are",
    "was",
    "be",
    "as",
}


@dataclass
class WordStats:
    counts: Counter[str]
    total: int


# Set up command-line arguments
def parse_arguments():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Find the most common words in a text file."
    )

    parser.add_argument("file_path", nargs="?", help="Path to the text file")

    parser.add_argument(
        "-n",
        "--number",
        type=int,
        default=10,
        help="Number of common words to display (default: 10)",
    )

    parser.add_argument(
        "--exclude", default=" ", help="Comma-separated words to exclude"
    )

    args = parser.parse_args()

    # Validate number
    if args.number <= 0:
        parser.error("Number must be greater than zero")

    return args


def read_file(file_path):
    """Read the contents of a text file"""
    if file_path:
        try:
            with open(file_path, encoding="utf-8") as file:
                return file.read()
        except (OSError, UnicodeDecodeError) as err:
            raise SystemExit(f"Could not read file: {err}")

    else:
        if sys.stdin.isatty():
            raise SystemExit("No input: give a file path or pipe text in.")
        return sys.stdin.read()


def count_words(text: str, stop_words: set[str]) -> WordStats:
    """Extract and count words, excluding stop words."""
    text = text.replace("\u2019", "'")
    words = re.findall(r"[a-z]+(?:['’-][a-z]+)*", text.lower())

    filtered_words = [word for word in words if word not in stop_words]

    # return Counter(filtered_words), len(filtered_words)
    return WordStats(counts=Counter(filtered_words), total=len(filtered_words))


def main():
    """Run the word_count program."""
    args = parse_arguments()

    # Combine default and user-supplied stop words
    stop_words = STOP_WORDS | {
        word.strip().lower() for word in args.exclude.split(",") if word.strip()
    }

    # Read file
    text = read_file(args.file_path)

    # Count words
    # word_counts, total_words = count_words(text, stop_words)

    stats = count_words(text, stop_words)

    # Display results
    print(f"\nTop {args.number} most common words:\n")

    for word, count in stats.counts.most_common(args.number):
        print(f"{word}: {count}")

    print(f"\nTotal words excluding stop words: {stats.total}")


if __name__ == "__main__":
    main()
