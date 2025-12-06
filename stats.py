def count_words(text):
    words = text.split()
    return len(words)

def count_characters(text):
    characters = {}

    for char in text:
        if char != " " and char != "\n":
            char = char.lower()
            characters[char] = characters.get(char, 0) + 1
    return characters    

def dictionary_sort(characters):
    new_dict = []
    for  char in characters:
        if char.isalpha():
            new_dict.append({"char": char, "count": characters[char]})
    
    new_dict.sort(key=sort_on, reverse=True)
    return new_dict

    
def sort_on(items):
    return items["count"]
