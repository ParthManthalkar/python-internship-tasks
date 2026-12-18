"""Task 3: Analyse a sentence - word count, longest word, word frequency."""

PUNCTUATION = ".,!?;:\"()"   # apostrophes are kept, e.g. "don't"


def analyze_sentence(sentence):
    """Return (word_count, longest_word, frequency_dictionary)."""
    # Step 1: lower-case the text and remove punctuation
    cleaned = sentence.lower().replace("-", " ")
    for mark in PUNCTUATION:
        cleaned = cleaned.replace(mark, "")

    # Step 2: split into a list of words (strip stray quote marks)
    words = [word.strip("'") for word in cleaned.split()]
    words = [word for word in words if word]
    if not words:
        return 0, "", {}

    # Step 3: find the longest word (first one wins if there is a tie)
    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word

    # Step 4: count each word using a dictionary
    frequency = {}
    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return len(words), longest, frequency


text = input("Enter a sentence: ")
count, longest_word, frequency = analyze_sentence(text)

print("Number of words :", count)
print("Longest word    :", longest_word)
print("Word frequency  :")
for word, times in frequency.items():
    print(f"  {word:<10} {times}")
