from stats import count_words
from stats import character_count
from stats import sort_char
import sys

def main():
    print("Usage: python3 main.py <path_to_book>")
    #sys.exit(1)
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    wordcount = count_words(text)
    print(f"Found {wordcount} total words")
    charcount = character_count(text)
    sorted_char_list = sort_char(charcount)
    print_report(sorted_char_list)
    print(sys.argv)

def get_book_text(path_to_file):
    with open(path_to_file) as p:
        return p.read()

def print_report(sorted_char_list):
    for item in sorted_char_list:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")


main()