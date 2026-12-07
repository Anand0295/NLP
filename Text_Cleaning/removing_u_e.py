# Removing urls, mentions, emojis

import re

text = "Hello @user!!! Visit https://text.com www.yahoo.com Anand 🤬"
cleaned = re.sub(r"http\S+|www\S+|@\S+|[^a-zA-Z\s]", "", text)
print(cleaned)

"""
OUTPUT:

Hello  Visit   Anand 
"""
