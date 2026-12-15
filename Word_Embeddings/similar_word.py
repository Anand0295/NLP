# Using Google's Pre-Trained Model
import gensim.downloader as vector

model = vector.load(
    "word2vec-google-news-300"
)  # Model trained on news data with 300 embedding size
word = "king"

similar_words = model.most_similar(word, topn=5)
print(similar_words)

print(
    "\n king-man+woman: "
)  # in king remve the features of man and add woman features => queen
print(
    model.most_similar(
        positive=["king", "women"],  # Adding woman features
        negative=["man"],  # Removing man features from king
        topn=5,
    )
)


"""
OUTPUT:

[('kings', 0.7138046622276306), ('queen', 0.6510956287384033), ('monarch', 0.6413194537162781), ('crown_prince', 0.6204219460487366), 
('prince', 0.6159993410110474)]

 king-man+woman: 
[('queen', 0.4827326238155365), ('queens', 0.466781347990036), ('kumaris', 0.4653734564781189), ('kings', 0.4558638632297516), 
('womens', 0.422832190990448)]
"""
