from nltk.stem import SnowballStemmer

snow = SnowballStemmer("german")

words = [
    "laufen",  # to run
    "läufer",  # runner
    "studien",  # studies
    "glückseligkeit",  # bliss / happiness
    "organisation",  # organization
    "absicht",  # intention
    "einfach",  # easy
    "gerecht",  # fair
    "häuser",  # houses
    "schönsten",  # most beautiful (superlative form of schön)
]

print("\n snowball stemmer results:")
for w in words:
    print(f"{w} -> {snow.stem(w)}")

"""
OUTPUT:

snowball stemmer results:
laufen -> lauf
läufer -> lauf
studien -> studi NOTE: root of studien is studie but it is not giving correct root
glückseligkeit -> glucksel NOTE: root of glückseligkeit is glückselig (or glück) but it is not giving correct root
organisation -> organisation NOTE: root of organisation is organisier (or organ) but it is not giving correct root
absicht -> absicht
einfach -> einfach
gerecht -> gerecht
häuser -> haus
schönsten -> schon NOTE: root of schönsten is schön but it is not giving correct root

Snowball stemmer is the advanced version of porter stemmer.
It is less aggressive than lancaster stemmer and more accurate than porter stemmer.
It is slower than lancaster stemmer.
"""
