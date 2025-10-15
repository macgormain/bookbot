from stats import count_words, char_count, build_sorted_char_list
import sys


def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

filepath = sys.argv[1]


def main():
    text = get_book_text(filepath)
    word_total = count_words(text)
    letters = char_count(text)
    sorted_chars = build_sorted_char_list(letters)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {word_total} total words")
    print("--------- Character Count -------")
    for row in sorted_chars:
        print(f"{row['char']}: {row['num']}")
    print("============= END ===============")

main()

# def main():
#     book_path = "books/frankenstein.txt"
#     text = get_book_text(book_path)
#     num_words = get_num_words(text)
#     print(f"Found {num_words} total words")


# def get_book_text(path):
#     with open(path) as f:
#         return f.read()


# def get_num_words(text):
#     words = text.split()
#     return len(words)


# main()
