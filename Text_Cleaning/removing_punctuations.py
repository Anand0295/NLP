# removing punctuation from a string using regular expressions
# unsing string module
import string
import re

text = "Hello!!! I have 2 cats, and 3 dogs."
cleaned = "".join(char.lower() for char in text if char not in string.punctuation)
print(cleaned)

text = "Hello!!! I have 2 cats, and 3 dogs."
cleaned_text = re.sub(r"[^\w\s]", "", text)
print(cleaned_text)

"""
OUTPUT:

hello i have 2 cats and 3 dogs
Hello I have 2 cats and 3 dogs
"""
