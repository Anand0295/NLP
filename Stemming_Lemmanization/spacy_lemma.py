import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("The children are running to the playground.")
print(
    [token.lemma_ for token in doc]
)  # lemma_ is a method to get the lemma of a token -> lemma is the root word of a word.

"""
OUTPUT:

['the', 'child', 'be', 'run', 'to', 'the', 'playground', '.']
"""
