
"""
Exercise: Text Analyzer

Analyze a paragraph using Python string operations.
"""

input_text = input("Enter a sentence or paragraph: ")
words = input_text.split()

print("1. Uppercase:", input_text.upper(), "| Lowercase:", input_text.lower())

print("2. Character count:", len(input_text), "| Word count:", len(words))

print("3. First word:", words[0], "| Last word:", words[-1])

word = input("Enter word to count: ")
print("4. Occurrences:", input_text.count(word))

old_word = input("Enter word to replace: ")
new_word = input("Enter replacement word: ")
print("5. Replaced text:", input_text.replace(old_word, new_word))

phrase = input("Enter phrase to check: ")
print("6. Starts with phrase:", input_text.startswith(phrase))

print("7. Reversed text:", input_text[::-1])
