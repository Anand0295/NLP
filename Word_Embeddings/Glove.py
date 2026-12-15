# Using Stanford's Pre-Trained Model "GloVe"
import gensim.downloader as vector

model = vector.load(
    "glove-wiki-gigaword-100"
)  # Model trained on wikipedia data with 100 embedding size
word = "king"

similar_words = model.most_similar(word, topn=5)
print(similar_words)

print(
    "\n king-man+woman: "
)  # in king remove the features of man and add woman features => queen
print(
    model.most_similar(
        positive=["king", "women"],  # Adding woman features
        negative=["man"],  # Removing man features from king
        topn=5,
    )
)

"""
OUTPUT:

[('prince', 0.7682329416275024), ('queen', 0.7507689595222473), ('son', 0.7020888328552246), 
('brother', 0.6985775828361511), ('monarch', 0.6977890729904175)]

 king-man+woman: 
[('queen', 0.5805265307426453), ('crown', 0.5185590982437134), ('monarch', 0.5170528888702393), 
('emperor', 0.5120739936828613), ('kingdom', 0.5096901059150696)]
"""
