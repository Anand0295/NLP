from nltk.stem import SnowballStemmer

snow = SnowballStemmer("english")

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

print("\n snowball stemmer results: ")
for w in words:
    print(w, "->", snow.stem(w))

"""
OUTPUT:

snowball stemmer results: 
running -> run
runner -> runner NOTE: root of runner is run but it is not giving correct root
studies -> studi NOTE: root of studies is study but it is not giving correct root
happiness -> happi NOTE: root of happiness is happy but it is not giving correct root
organization -> organ NOTE: root of organization is organize but it is not giving correct root
intention -> intent
easily -> easili NOTE: root of easily is easy but it is not giving correct root
fairly -> fair 

Snowball stemmer is the advanced version of porter stemmer. 
It is less aggressive than lancaster stemmer and more accurate than porter stemmer. 
It is slower than lancaster stemmer. 
"""
