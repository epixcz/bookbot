import sys
from stats import count_words, count_characters, dictionary_sort

def get_book_text(filepath):
    with open(filepath, 'r', encoding='utf-8') as file:
        return file.read()

def main():

    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_text = get_book_text(sys.argv[1])
    word_count = count_words(book_text)
    characters = count_characters(book_text)
    sorted_characters = dictionary_sort(characters)
    print(f'============ BOOKBOT ============')
    print(f'Analyzing book found at {sys.argv[1]}...')
    print(f'----------- Word Count ----------')
    print(f'Found {word_count} total words.')     
    print(f'-------- Character Count -------')
    for item in sorted_characters:
        print(f'{item["char"]}: {item["count"]}')
    print(f'============= END ===============')
main()