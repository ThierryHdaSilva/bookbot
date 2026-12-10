import sys
from stats import (
    chars_dict_to_sorted_list,
    character_counts,
    get_book_text,
    word_counts,
)


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    # O restante da main() segue aqui.

    num_words = word_counts(book_text)
    

    char_counts = character_counts(book_text)
    sorted_list = chars_dict_to_sorted_list(char_counts)
    
    print_report(book_path, num_words, sorted_list)
    


def print_report(book_path, num_words, sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for chares in sorted_list:
        if chares[0].isalpha():
            print(f"{chares[0]}: {chares[1]}")
    print("============= END ===============")


if __name__ == "__main__":
    main()