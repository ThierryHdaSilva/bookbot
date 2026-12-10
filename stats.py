def get_book_text(path_to_file: str) -> str:
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents


def word_counts(book_text: str) -> int:
    return len(book_text.split())


def character_counts(text: str) -> dict[str, int]:
    character_dict = {}
    for char in text.lower():
        character_dict[char] = character_dict.get(char, 0) + 1
    return character_dict


def sort_on(item: tuple[str, int]) -> int:
    return item[1]


def chars_dict_to_sorted_list(chars_dict: dict[str, int]) -> list[tuple[str, int]]:
    char_list = list(chars_dict.items())
    return sorted(char_list, reverse=True, key=sort_on)