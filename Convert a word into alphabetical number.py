# Convert a word into alphabetical numbers
word = input("Enter a word: ")
print("Number code: ", end="")
for letter in word.upper():
    print(ord(letter) - 64, end=" ")
print()