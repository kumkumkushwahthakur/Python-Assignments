
words = ["apple", "banana", "watermelon", "mango", "strawberry"]

longest_word = max(words, key=lambda word: len(word))

print("Longest word is:", longest_word)
print("Length:", len(longest_word))
