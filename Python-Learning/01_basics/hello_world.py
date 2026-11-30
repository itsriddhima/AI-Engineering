'''
print("Hello World!")
'''

for characters in "Python":
      print(characters)

input_string = input("Enter a string: ")

vowels = input_string.count("a") + input_string.count("e") + input_string.count("i") + input_string.count("o") + input_string.count("u")
print(f"Number of vowels in the string: {vowels}")

words=input_string.split()
letters = list(input_string)
print(letters)