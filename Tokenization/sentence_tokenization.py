import nltk
from nltk.tokenize import sent_tokenize  # a function for sent token

nltk.download(
    "punkt"
)  # it is a model trained to perform tokenization it look in lookup table to the tokenization

nltk.download("punkt_tab")  # lookup table contains rules to da tokenization

text = """Artificial Intelligence is transforming industries . It helps automate repetitive tasks.Are you excited to learn NLP? Let's get started"""

print(sent_tokenize(text))

"""
OUTPUT: 

['Artificial Intelligence is transforming industries .', 'It helps automate repetitive tasks.Are you excited to learn NLP?', "Let's get started"]
"""
