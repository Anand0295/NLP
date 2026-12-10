# Stemming & Lemmatization

A concise reference guide covering text normalization techniques in Natural Language Processing (NLP).

---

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

---

# Lemmatization

## What is Lemmatization?

* Process of reducing a word to its canonical base or dictionary form, known as the **lemma**.
* Uses **lexical knowledge, morphological analysis, and Part-of-Speech (POS)** context rather than blindly chopping affixes.
* Produces valid dictionary words and preserves grammatical and semantic meaning (e.g., `better` $\rightarrow$ `good`, `corpora` $\rightarrow$ `corpus`).

## Why Lemmatization is Important?

* **Preserves linguistic accuracy:** Keeps output forms as valid words, avoiding awkward or ambiguous root fragments.
* **Improves semantic tasks:** Helps in information retrieval, text summarization, question answering, and machine translation where exact meaning matters.
* **Handles irregular forms cleanly:** Maps irregular verbs, plurals, and comparatives to their true base form without needing manual rule tweaks.

## Lemmatization Techniques & Comparison

1. **WordNet Lemmatizer**
2. **spaCy Lemmatizer**

| Lemmatizer | Approach | POS Dependency | Speed | Key Note |
| :--- | :--- | :--- | :--- | :--- |
| **WordNet (NLTK)** | Lexical dictionary lookup (WordNet) | Yes (defaults to noun if not given) | Moderate | Lightweight and classic; requires POS tag for best results |
| **spaCy** | Statistical/neural POS + lookup & rules | Built-in pipeline POS tagging | Fast | Production-friendly; handles multi-token context well |

## How Each Technique Works

### 1. WordNet Lemmatizer

* Looks up words in the **WordNet** lexical database to find their lemma.
* Often requires passing a POS tag (such as noun, verb, adjective, or adverb); otherwise, it defaults to treating the word as a noun (e.g., `running` stays `running` as a noun, but becomes `run` as a verb).

### 2. spaCy Lemmatizer

* Uses spaCy's trained NLP pipeline to determine POS tags and morphological features in context.
* Combines lookup tables, morphological rules, and statistical models to return accurate lemmas across supported languages.

## Downsides of Lemmatization

* **Slower than stemming:** Dictionary lookups and POS tagging add computational overhead on large corpora.
* **POS tag sensitivity:** Incorrect POS tags can lead to wrong lemmas (e.g., tagging `saw` as a noun vs. verb).
* **Out-of-vocabulary / slang terms:** New slang, brand names, or domain jargon may not appear in lexical databases and remain unchanged.
