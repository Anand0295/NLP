# Generating word embedding from text
import gensim.downloader as api
import numpy as np

"""
 Load the pre-trained model "Word2Vec Google News vector" where this model is trained on google news data and each word its giving the vector size of 300.
 Model is of size 1.6 gb
"""
model = api.load("word2vec-google-news-300")

text = "Machine Learning is Amazing"

# preprocessing step
words = [
    word for word in text.lower().split() if word in model.key_to_index
]  # check word is present in vocabulary or not

if words:
    vector = np.mean(
        [model[word] for word in words], axis=0
    )  # to get embedding for whole sentence we are doing
    print("Vector Shape: ", vector.shape)  # to check vector size
    print("Vector [first 20 dimensions]:\n", vector[:20])  # first 20 vectors

else:
    print("no word is in the model vocabulary")

"""
OUTPUT:

Vector Shape:  (300,)
Vector [first 20 dimensions]:
 [ 0.06206512  0.01428986  0.00054932  0.05419922  0.02087402  0.137146
  0.08221436 -0.03723145  0.01062012  0.07180786 -0.03710938 -0.11242676
 -0.01864624 -0.14025879  0.11431885  0.15393066 -0.03057861  0.1887207
  0.03552246 -0.07098389]
"""
