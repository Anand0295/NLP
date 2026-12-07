# Before running this program we have to download the en_core_web_sm model
# (en-english , core-features,web-trained on large website data,sm-small model)
# To download python -m spacy download en_core_web_sm


# nltk-for smaller task,larning ,reasearch
# spacy-real time large data can handle


import spacy

nlp = spacy.load("en_core_web_sm")

doc = nlp(
    """Wow!! 👋 I bought this smartphone for rs29,999, and it's amazing! 🏏 The battery lasts only 6hours. Thanks @mobileHub! visit http://www.mobilehub.com. I'd definitely buy again! #HappyCustomer"""
)
# print(doc)
tokens = [token.text for token in doc.sents]
print(tokens)

"""
OUTPUT:

['Wow!!', "👋 I bought this smartphone for rs29,999, and it's amazing!", '🏏', 'The battery lasts only 6hours.', 'Thanks @mobileHub!', 'visit http://www.mobilehub.com.', "I'd definitely buy again!", '#HappyCustomer']
"""
