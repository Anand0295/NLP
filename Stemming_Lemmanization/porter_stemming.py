from nltk.stem import PorterStemmer

porter = PorterStemmer()

words = [
    "running",
    "runner",
    "studies",
    "happiness",
    "organization",
    "intention",
    "easily",
    "fairly",
]

print("\n porter stemmer results: ")
for w in words:
    print(w, "->", porter.stem(w))

""" 
OUTPUT:

 porter stemmer results: 
running -> run
runner -> runner NOTE: root of runner is run but it is not giving correct root
studies -> studi NOTE: root of studies is study but it is not giving correct root
happiness -> happi NOTE: root of happiness is happy but it is not giving correct root
organization -> organ NOTE: root of organization is organize but it is not giving correct root
intention -> intent 
easily -> easili NOTE: root of easily is easy but it is not giving correct root
fairly -> fairli NOTE: root of fairly is fair but it is not giving correct root

Cuts the words to their root form. 
It is less aggressive than lancaster stemmer. 
It is slower than lancaster stemmer but it is more accurate than lancaster stemmer.
"""
