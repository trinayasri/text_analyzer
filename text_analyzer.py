import string

text = input("Enter a paragraph:\n")

# Character count
characters = len(text)

# Word count
words = text.split()
word_count = len(words)

# Sentence count
sentence_count = 0
for ch in text:
    if ch in ".!?":
        sentence_count += 1

# Vowels, consonants, digits, spaces
vowels = 0
consonants = 0
digits = 0
spaces = 0

for ch in text:
    if ch.lower() in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1
    elif ch == " ":
        spaces += 1

# Longest and shortest word
clean_words = []

for word in words:
    word = word.strip(string.punctuation)
    if word != "":
        clean_words.append(word)

longest = max(clean_words, key=len)
shortest = min(clean_words, key=len)

# Palindrome words
palindrome_words = []

for word in clean_words:
    if len(word) > 1 and word.lower() == word[::-1].lower():
        palindrome_words.append(word)

# Word Frequency
frequency = {}

for word in clean_words:
    word = word.lower()

    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

# Search Word
search = input("\nEnter word to search: ").lower()

if search in frequency:
    print(f"\n'{search}' found {frequency[search]} time(s).")
else:
    print(f"\n'{search}' not found.")

# Results
print("\n========== TEXT ANALYSIS ==========")

print("Characters :", characters)
print("Words      :", word_count)
print("Sentences  :", sentence_count)
print("Vowels     :", vowels)
print("Consonants :", consonants)
print("Digits     :", digits)
print("Spaces     :", spaces)
print("Longest Word :", longest)
print("Shortest Word:", shortest)

print("\nPalindrome Words:")

if palindrome_words:
    for word in palindrome_words:
        print(word)
else:
    print("None")

print("\nWord Frequency")

for word, count in frequency.items():
    print(word, ":", count)