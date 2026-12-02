import nltk  # Natural Language Toolkit

from nltk.corpus import stopwords

nltk.download("stopwords")

# # text = "i absolutely love this mobile phone because it is very fast"
# # words = text.split()

# words = [
#     "i",
#     "absolutely",
#     "love",
#     "this",
#     "mobile",
#     "phone",
#     "because",
#     "it",
#     "is",
#     "very",
#     "fast",

# print(words)
# filtered = [
#     word for word in words if word not in nltk.corpus.stopwords.words("english")
# ]
# print(filtered)

st_words = stopwords.words("english")
print(st_words)
print(len(st_words))
