from sklearn.feature_extraction.text import TfidfVectorizer

corpus = [
    "The phone is good",
    "The camera is good",
    "The battery is good",
    "The charger is good",
]

vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(corpus)

print("TF - IDF values:")
print(tfidf_matrix)  # sparse matrix

print(vectorizer.get_feature_names_out())

print("\n TF - IDF values in Matrix form: ")
print(tfidf_matrix.toarray())

"""
OUTPUT:

TF - IDF values:
<Compressed Sparse Row sparse matrix of dtype 'float64'
        with 16 stored elements and shape (4, 7)>
  Coords        Values
  (0, 6)        0.38713857123192547
  (0, 5)        0.7418700560027411
  (0, 4)        0.38713857123192547
  (0, 3)        0.38713857123192547
  (1, 6)        0.38713857123192547
  (1, 4)        0.38713857123192547
  (1, 3)        0.38713857123192547
  (1, 1)        0.7418700560027411
  (2, 6)        0.38713857123192547
  (2, 4)        0.38713857123192547
  (2, 3)        0.38713857123192547
  (2, 0)        0.7418700560027411
  (3, 6)        0.38713857123192547
  (3, 4)        0.38713857123192547
  (3, 3)        0.38713857123192547
  (3, 2)        0.7418700560027411
['battery' 'camera' 'charger' 'good' 'is' 'phone' 'the']

 TF - IDF values in Matrix form: 
[[0.         0.         0.         0.38713857 0.38713857 0.74187006
  0.38713857]
 [0.         0.74187006 0.         0.38713857 0.38713857 0.
  0.38713857]
 [0.74187006 0.         0.         0.38713857 0.38713857 0.
  0.38713857]
 [0.         0.         0.74187006 0.38713857 0.38713857 0.
  0.38713857]]

"""
# ------------------------------------------------------------------

# To get idf score seperately

print("\n idf values:")
for ele1, ele2 in zip(vectorizer.get_feature_names_out(), vectorizer.idf_):
    print(ele1, ":", ele2)  # idf value for each vocabulary

print("\n Vocabulary indexes:")
print(vectorizer.vocabulary_)  # to get the index of each vocabulary

"""
OUTPUT:

idf values:
battery : 1.916290731874155
camera : 1.916290731874155
charger : 1.916290731874155
good : 1.0
is : 1.0
phone : 1.916290731874155
the : 1.0

Vocabulary indexes:
{'the': 6, 'phone': 5, 'is': 4, 'good': 3, 'camera': 1, 'battery': 0, 'charger': 2}
"""
