# Text Cleaning 

## What is Text Cleaning in NLP?

* Process of preparing and transforming raw text data into a clean, structured format for machine learning models.
* Involves removing noise, inconsistencies, and irrelevant information to improve data quality and NLP task performance.

## Why is Text Cleaning Important?

* **Improves Model Performance:** Better feature extraction by reducing noise and irrelevant tokens.
* **Reduces Vocabulary Size:** Minimizes unique tokens, making it easier for models to learn patterns.
* **Enhances Data Consistency:** Standardizes text so identical or similar words are treated uniformly.
* **Facilitates Downstream Tasks:** Essential for sentiment analysis, NER, and machine translation to focus on meaningful signals.

## Common Text Cleaning Techniques

| Technique | Purpose | Example / Action |
| :--- | :--- | :--- |
| **Lowercasing** | Ensures case uniformity | `"Apple"` $\rightarrow$ `"apple"` |
| **Removing Punctuation** | Strips non-meaningful symbols | `"Hello, world!"` $\rightarrow$ `"Hello world"` |
| **Removing Stop Words** | Filters out high-frequency filler words | Removes `"the"`, `"is"`, `"and"` |
| **Tokenization** | Splits text into individual words/tokens | `"NLP is fun"` $\rightarrow$ `["NLP", "is", "fun"]` |
| **Removing Special Chars & Numbers** | Eliminates non-alphabetic noise (task-dependent) | `"Item #42!"` $\rightarrow$ `"Item "` |
| **Stemming & Lemmatization** | Reduces words to base or dictionary root forms | `"running"` $\rightarrow$ `"run"` |
| **Removing Extra Whitespace** | Cleans redundant spaces, tabs, and line breaks | `"hi   there\n"` $\rightarrow$ `"hi there"` |
| **Handling Misspellings & Typos** | Corrects spelling errors for consistent tokens | `"recieve"` $\rightarrow$ `"receive"` |
| **Removing HTML Tags & URLs** | Strips markup and links from web-scraped text | `"<p>Visit http://x.com</p>"` $\rightarrow$ `"Visit "` |
| **Removing Emojis & Emoticons** | Removes visual symbols when not needed for sentiment | `"Great 😊"` $\rightarrow$ `"Great "` |
| **Handling Contradictions** | Resolves conflicting statements or negations | Standardizes `"not bad"` / contradictory phrases |

## Regular Expressions (Regex) in Text Cleaning

* **What is Regex?** A pattern-matching phenomenon/tool of writing a pattern to extract small, relevant data from huge text data, or to search, validate, and manipulate text efficiently.
* **Basic Syntax:** `import re` $\rightarrow$ `var = re.findall('pattern', 'data'/variable)`
* **Common Uses:** Removing punctuation/HTML tags, extracting emails/phone numbers, and matching specific word patterns.

### Core Regex Methods (`re` module)

| Method | Syntax | What It Does | Common Use Case |
| :--- | :--- | :--- | :--- |
| **`re.findall()`** | `re.findall('pattern', data)` | Returns a **list** of all non-overlapping matches of `pattern` in `data`. | Extracting emails, hashtags, or digits from huge data. |
| **`re.sub()`** | `re.sub('pattern', repl, data)` | Returns a **new string** with all matches of `pattern` replaced by `repl`. | Removing punctuation, URLs, or extra spaces. |

### Regex Patterns & Quantifiers Cheat Sheet

| Pattern | Matches |
| :--- | :--- |
| `[A-Z]` | Match 1 uppercase character (`A` to `Z`) |
| `[a-z]` | Match 1 lowercase character (`a` to `z`) |
| `[0-9]` | Match 1 digit character (`0` to `9`) |
| `[A-Za-z0-9]` | Match 1 uppercase, 1 lowercase, or 1 digit character |
| `\` (Backslash) | Escape character used to remove special meaning (except `-`) |
| `[A-Z]{m,n}` | Match `m` to `n` uppercase characters |
| `[A-Z]{n}` | Match exactly `n` uppercase characters |
| `+` | Match 1 to $n$ occurrences (1 or more characters) |
| `*` | Match 0 or more occurrences |
| `?` | Match 0 to 1 occurrence (0 or 1 character) |
| `\s` | Match 1 single whitespace |
| `\S` | Match 1 non-whitespace character |
| `\w` | Match 1 alphanumeric character (letters, digits, `_`) |
| `\W` | Match 1 non-alphanumeric character |
| `\b` | Match word boundary (space/boundary around the string) |
| `\d` | Match 1 digit (`0-9`) |
| `\D` | Match 1 non-digit character |
| `^` | Matches the beginning of a string |
| `[^...]` | Negated character set — matches anything **except** the characters inside (e.g., `[^a-zA-Z0-9\s]`) |

## Downsides of Text Cleaning

* **Over-cleaning:** Removing punctuation, numbers, or emojis when they carry vital meaning (e.g., `"😊"` or `"!"` in sentiment analysis, or prices/dates in finance).
* **Stop-word loss of negation:** Removing words like `"not"` or `"no"` can flip sentiment (`"not good"` $\rightarrow$ `"good"`).
* **Blind lowercasing:** Destroys distinctions for Named Entity Recognition (e.g., `"Apple"` the company vs. `"apple"` the fruit, or `"US"` vs. `"us"`).


## Live App

[NLP Text cleaning and stopword removal app (Streamlit)](https://9sig99flcm4qdp2r5qkkq3.streamlit.app)
