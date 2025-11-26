def main():
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    wordcount = count_words(text)
    print(f"Found {wordcount} total words")

def get_book_text(path_to_file):
    with open(path_to_file) as p:
        return p.read()

def count_words(book_text):
    words = book_text.split()
    wordlength = len(words)
    return wordlength


main()