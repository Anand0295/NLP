from sklearn.feature_extraction.text import CountVectorizer
import pandas as pd

sentences = [
    "The cake was delicious and fresh and good cake",
    "The bread was fresh and soft",
    "Fresh cake and bread every day",
]

# BoW Technique

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(sentences)
df = pd.DataFrame(X.toarray())
print("BoW: ")
print(df)
print("\n")

# Term frequency representation

df_tf = df.div(df.sum(axis=1), axis=0)  # NOTE:
print("TF normalized: ")
print(vectorizer.get_feature_names_out())
print(df_tf)

"""
OUTPUT:

BoW: 
   0   1   2   3   4   5   6   7   8   9   10
0   2   0   2   0   1   0   1   1   0   1   1
1   1   1   0   0   0   0   1   0   1   1   1
2   1   1   1   1   0   1   1   0   0   0   0


TF normalized: 
['and' 'bread' 'cake' 'day' 'delicious' 'every' 'fresh' 'good' 'soft'
 'the' 'was']
         0         1         2         3         4         5         6         7         8         9         10
0  0.222222  0.000000  0.222222  0.000000  0.111111  0.000000  0.111111  0.111111  0.000000  0.111111  0.111111
1  0.166667  0.166667  0.000000  0.000000  0.000000  0.000000  0.166667  0.000000  0.166667  0.166667  0.166667
2  0.166667  0.166667  0.166667  0.166667  0.000000  0.166667  0.166667  0.000000  0.000000  0.000000  0.000000
"""
