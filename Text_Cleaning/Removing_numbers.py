# Removing numbers from a string using regular expressions

text = "hello i have 2 cats and 3 dogs."
cleaned = "".join(char for char in text if not char.isdigit())
print(cleaned)

# import re
# text="hello i have 2 cats and 3 dogs."
# cleaned_text = re.sub(r'\d+', '', text)
# print(cleaned_text)

"""
OUTPUT:

hello i have  cats and  dogs.
"""
