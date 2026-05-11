# POS Tagging using NLTK

import nltk
from nltk.tokenize import word_tokenize

sentence = input("Enter a sentence: ")

# Tokenize sentence
tokens = word_tokenize(sentence)

# POS Tagging
tags = nltk.pos_tag(tokens)

print("\nPOS Tags:\n")

for word, tag in tags:
    print(word + "/" + tag)