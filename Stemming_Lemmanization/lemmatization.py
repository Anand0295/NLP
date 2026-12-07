# Lemmatization Techniques
from nltk.stem import WordNetLemmatizer

# from nltk.corpus import wordnet # wordnet is a dictionary also called as lexical database which is used to find root word of a word. It is used by lemmatizer to find root word of a word.
# root word is also called as lemma.
import nltk

nltk.download("wordnet")
nltk.download("omw-1.4")  # for multilingual wordnet it is a version of dictionary

lemmatizer = WordNetLemmatizer()

print(
    lemmatizer.lemmatize("running", pos="v")
)  # by default lemmatizer cant go in dict and
# find root word so need to give part of speech running as verb 'v' to find root word
print(
    lemmatizer.lemmatize("better", pos="a")
)  # better is adjective so pos='a' to find root word

"""
OUTPUT:
run
good
"""
