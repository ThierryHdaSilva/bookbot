# bookbot

BookBot is my first [Boot.dev](https://www.boot.dev) project!

BookBot is a Python command-line program that reads a plain-text book and prints a word count and a report of the most frequent letters. It counts words by separating the text at whitespace. Letter counts are case-insensitive, and the report lists them from most to least frequent.

## Run BookBot

You need Python 3.9 or later. The project uses only the Python standard library.

From the project directory, pass the path to a text file.

```bash
python3 main.py books/frankenstein.txt
```

Use your own copy of `frankenstein.txt` or pass the path to any other text file. The sample below creates a small input so you can try the program without downloading a book.

## Example

```bash
mkdir -p books
printf 'Book bot\n' > books/sample.txt
python3 main.py books/sample.txt
```

```text
============ BOOKBOT ============
Analyzing book found at books/sample.txt...
----------- Word Count ----------
Found 2 total words
--------- Character Count -------
o: 3
b: 2
k: 1
t: 1
============= END ===============
```

## Project files

- `main.py` reads the command-line argument and prints the report.
- `stats.py` reads the text file, counts words and characters, and sorts the character counts.
