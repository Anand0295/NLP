from gensim.models import Word2Vec

# Tokenized sentences
sentences = []

# Repeat the similar contexts many times
for _ in range(
    300
):  # we are adding this small dataset for 300 times in list to make it large
    sentences.append(["king", "queen", "royal", "palace", "crown", "kingdom"])
    sentences.append(["king", "rules", "kingdom", "crown"])
    sentences.append(["queen", "rules", "kingdom", "crown"])
    sentences.append(["prince", "king", "royal", "palace"])
    sentences.append(["princess", "queen", "royal", "palace"])

    sentences.append(["dog", "puppy", "pet", "animal"])
    sentences.append(["cat", "kitten", "pet", "animal"])

    sentences.append(["apple", "mango", "banana", "fruit"])
    sentences.append(["orange", "banana", "fruit"])

    sentences.append(["car", "bus", "truck", "vehicle"])

# Train Word2Vec model
model = Word2Vec(
    sentences=sentences,  # 300 times this dataset is present
    vector_size=50,  # embedding size is 50 for each word
    window=2,  # surrounding words/context words
    min_count=1,  # word should be present for at least 1 time then only it will be considered for training else dont learn the word
    sg=0,  # sg means skip-gram, 0= CBOW, 1=Skip-Gram, in this data all the words are similar so CBOW becoz we dont have any rare words
    epochs=100,  # how many times models will learn entire dataset
    workers=1,  # 1 CPU thread will work
    seed=42,  # random set use same order of dataset
)

# Display Vocabulary
print("Vocabulary")
print(model.wv.index_to_key)  # wv -> word2vec

# Find similar words
print("\nWords similar to 'queen' : ")
print(model.wv.most_similar("queen", topn=5))  # Top 5 words

print("\nWords similar to 'cat' : ")
print(model.wv.most_similar("cat", topn=5))

print("\nSimilarity between king and queen:  ")
print(model.wv.similarity("king", "queen"))


"""
OUTPUT:

Vocabulary
['kingdom', 'crown', 'palace', 'royal', 'queen', 'king', 'fruit', 'banana', 'animal', 'pet', 'rules', 'vehicle', 'truck', 'bus', 
'car', 'orange', 'mango', 'apple', 'kitten', 'cat', 'puppy', 'dog', 'princess', 'prince']

Words similar to 'queen' : 
[('prince', 0.5923896431922913), ('king', 0.5206000804901123), ('crown', 0.46170544624328613), ('kingdom', 0.44710028171539307), 
('palace', 0.4072965383529663)]

Words similar to 'cat' : 
[('puppy', 0.5154309272766113), ('animal', 0.47654786705970764), ('kitten', 0.4622969925403595), ('dog', 0.43421387672424316), 
('pet', 0.41019895672798157)]

Similarity between king and queen: 
0.52060014
"""
