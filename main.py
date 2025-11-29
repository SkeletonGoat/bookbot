def main():
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    wordcount = count_words(text)
    print(f"Found {wordcount} total words")
    charcount = character_count(text)
    print(charcount)

def get_book_text(path_to_file):
    with open(path_to_file) as p:
        return p.read()

from stats import count_words
from stats import character_count


main()