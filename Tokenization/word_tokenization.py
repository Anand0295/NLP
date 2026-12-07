# Word level tokenization using split()
# text="My name😒 is1 Mohan!!!"
# print(text.split())

# split() method cannot handle punctuations,numbers,emojis

# using nltk.word_tokenization()
# import nltk
from nltk.tokenize import word_tokenize
# nltk.download("punkt")
# nltk.download("punkt_tab")

text = "absolutely!!! love1 phone😂 camera quality amazing battery lasts hours worth"
print(word_tokenize(text))

"""
OUTPUT:

['absolutely', '!', '!', '!', 'love1', 'phone😂', 'camera', 'quality', 'amazing', 'battery', 'lasts', 'hours', 'worth']
"""
