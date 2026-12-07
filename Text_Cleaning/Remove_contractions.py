import contractions

text = "I can't believe it's already 2026! I'm excited for the new opportunities."
expanded_text = contractions.fix(text)
print(expanded_text)

"""
OUTPUT:

I cannot believe it is already 2026! I am excited for the new opportunities.
"""
