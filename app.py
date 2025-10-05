# 🥇 Best way: Using spaCy for tokenization
import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("I love NLP so much! ( i do not)")

tokens = [token.text for token in doc]
print("🥇 spaCy tokens:", tokens)
# Output: ['I', 'love', 'NLP', 'so', 'much', '!', '(', 'i', 'do', 'not', ')']

# 🥈 Second way: Using NLTK for word and sentence tokenization
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize

nltk.download('punkt')  # Only needed the first time

text = "Hello there! I love NLP, it's awesome.( not at all)"

# Tokenize into words
words = word_tokenize(text)
print("🥈 NLTK word tokens:", words)

# Tokenize into sentences
sentences = sent_tokenize(text)
print("🥈 NLTK sentences:", sentences)

# ⚡ Extra: Using Python split or regex
import re

text = "preprocessing is important"

# Split by spaces
tokens_simple = text.split()
print("Simple split tokens:", tokens_simple)

# Regex to match words
tokens_regex = re.findall(r"\b\w+\b", text)
print("Regex tokens:", tokens_regex)

# Regex examples
print(re.findall(r"process", text))      # matches substring 'process'
print(re.findall(r"\bprocess\b", text))  # matches 'process' as a whole word only

# Notes:
# - r"..." is a raw string; Python ignores \n, \t, etc.
# - \b = word boundary, \w = letter, digit, or underscore
