"""EdBytes practice pack: a word report from a text file.

Run:  python word_report.py              (reads notes.txt beside this script)
      python word_report.py other.txt    (reads another file)
Windows: use py -3 instead of python. Standard library only.
notes.txt is invented sample text.
"""
import sys
from pathlib import Path

PUNCTUATION = ".,!?;:\"()"
DEFAULT_FILE = Path(__file__).with_name("notes.txt")


def read_text(path):
    """Return the whole text of the file at path."""
    # TODO: open the file inside a with-block using encoding="utf-8" and return its text.
    # TODO: a missing file raises FileNotFoundError. Catch it here or in main()
    #       and print a friendly message instead of a traceback.
    return ""


def clean_words(text):
    """Return a list of lowercase words with PUNCTUATION stripped from both ends."""
    # TODO: split the text, lowercase each piece, strip PUNCTUATION and skip empty pieces.
    return []


def top_words(words, how_many=5):
    """Return (word, count) pairs, most common first."""
    # TODO: count the words with a dictionary or collections.Counter.
    return []


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_FILE
    print(f"Word report for {path.name}")
    text = read_text(path)
    if not text:
        print("No text was read yet. Complete read_text() in word_report.py.")
        return
    # TODO: print the number of lines (count every line, including the blank one).
    # TODO: print the number of words (pieces separated by spaces or new lines).
    # TODO: print the five most common cleaned words with their counts.


if __name__ == "__main__":
    main()
