# Spell Checker using TextBlob

from textblob import TextBlob

sentence = input("Enter a sentence: ")

blob = TextBlob(sentence)

corrected = blob.correct()

print("\nCorrected Sentence:")
print(corrected)

# Show changes
original_words = sentence.split()
corrected_words = str(corrected).split()

print("\nCorrections Made:\n")

for o, c in zip(original_words, corrected_words):

    if o != c:
        print(o, "->", c)