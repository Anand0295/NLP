# Creating BoW

from sklearn.feature_extraction.text import CountVectorizer  # class to perform BoW

sentences = [
    " love phone camera amazing love love",
    "phone battery lasts hours",
    "camera quality amazing love battery ",
]

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(sentences)
print(X)

# if i directly print x i get sparse matrix and to convert it into dense matrix we have to convert it to array

print(vectorizer.get_feature_names_out())  # gets all the unique words
print(X.toarray())

"""
OUTPUT:

<Compressed Sparse Row sparse matrix of dtype 'int64'
        with 13 stored elements and shape (3, 8)>
  Coords        Values
  (0, 5)        3
  (0, 6)        1
  (0, 2)        1
  (0, 0)        1
  (1, 6)        1
  (1, 1)        1
  (1, 4)        1
  (1, 3)        1
  (2, 5)        1
  (2, 2)        1
  (2, 0)        1
  (2, 1)        1
  (2, 7)        1
['amazing' 'battery' 'camera' 'hours' 'lasts' 'love' 'phone' 'quality']
[[1 0 1 0 0 3 1 0]
 [0 1 0 1 1 0 1 0]
 [1 1 1 0 0 1 0 1]]
"""
