from collections import Counter

def count_words(book_text):
    words = book_text.split()
    wordlength = len(words)
    return wordlength

def character_count(text):
    lowercase_text = text.lower()
    cha_count = Counter(lowercase_text)
    return cha_count
