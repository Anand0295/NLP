# Stemming

## What is Stemming?

* Process of reducing a word to its base or root form.
* **Rule-based** approach that chops off prefixes and suffixes (note: **Lancaster stemming** uses a dictionary-based lookup alongside rules).
* The resulting root form may not be a valid dictionary word, though it represents the core meaning of the word.

## Why Stemming is Important?

* **Reduces vocabulary size:** Minimizes the number of unique words in a text corpus.
* **Improves efficiency:** Speeds up NLP tasks like text classification, sentiment analysis, and search engine indexing.
* **Groups similar meanings:** Maps related word forms together to improve model and retrieval accuracy.

## Stemming Techniques & Comparison

1. **Porter Stemmer**
2. **Snowball Stemmer**
3. **Lancaster Stemmer**

| Stemmer | Approach | Aggressiveness | Speed | Languages | Key Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Porter** | Rule-based (sequential steps) | Moderate | Moderate | English | Classic baseline (1980) |
| **Snowball (Porter2)** | Improved rule-based + exceptions | Balanced | Moderate | Multilingual | More accurate than Porter; less aggressive than Lancaster |
| **Lancaster** | Dictionary lookup + iterative rules | Very High | Fastest | English | Prone to **over-stemming** |

## How Each Technique Works

### 1. Porter Stemmer
* Applies a sequential series of rules to remove suffixes and prefixes.
* Evaluates rules across multiple steps based on word length and suffix patterns.

### 2. Snowball Stemmer (Porter2)
* Improved version of Porter's algorithm designed for higher accuracy and broader language support.
* Uses more sophisticated suffix-stripping rules along with rules for irregular word forms and exceptions.

### 3. Lancaster Stemmer
* Uses a **dictionary-based** approach combined with aggressive iterative rules.
* Looks up words in a pre-defined dictionary of root words and replaces them with their base form if found.
* Falls back to aggressive prefix/suffix removal rules if not found, which often leads to over-stemming.

## Downsides of Stemming

* **Over-stemming:** Unrelated words or distinct meanings collapse into the same stem (e.g., `organization` $\rightarrow$ `organ`, `schönsten` $\rightarrow$ `schon`).
* **Under-stemming:** Related words fail to reduce to the same base stem (e.g., `running` $\rightarrow$ `run`, while `runner` $\rightarrow$ `runner`).
* **Non-dictionary roots:** Output stems are frequently truncated, invalid words (e.g., `studies` $\rightarrow$ `studi`, `happiness` $\rightarrow$ `happi`).
