# Bag of Words (BoW)

## What is Bag of Words (BoW)?

* A fundamental text representation technique in Natural Language Processing (NLP) that converts raw text into fixed-length numerical vectors.
* Treats each sentence or text sample as an unordered collection ("bag") of words, counting how often each word appears while disregarding grammar and word order.

## Why We Use Bag of Words?

* **Machine learning compatibility:** Machine learning algorithms cannot process raw text directly; they require numerical input features.
* **Captures word presence and frequency:** Highlights which words appear in a document and how frequently they occur, helping models identify key topics or patterns.

## Key Concepts

* **Document:** A single unit of text being analyzed (e.g., **each sentence is treated as a document**, review, or email).
* **Vocabulary:** The complete set of unique words extracted across **all** documents in the dataset.
* **BoW Vector:** A numerical array representing a single document, where each position corresponds to a word in the vocabulary and holds its frequency count (or binary presence).

## BoW Representation Example

Consider a small dataset of 3 documents (sentences):

* **Doc 1:** `the phone is good good`
* **Doc 2:** `the camera is good`
* **Doc 3:** `the battery is bad`

**Extracted Vocabulary:** `[the, phone, is, good, camera, battery, bad]`

| Document | `the` | `phone` | `is` | `good` | `camera` | `battery` | `bad` | BoW Vector |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Doc 1** | `1` | `1` | `1` | `2` | `0` | `0` | `0` | `[1, 1, 1, 2, 0, 0, 0]` |
| **Doc 2** | `1` | `0` | `1` | `1` | `1` | `0` | `0` | `[1, 0, 1, 1, 1, 0, 0]` |
| **Doc 3** | `1` | `0` | `1` | `0` | `0` | `1` | `1` | `[1, 0, 1, 0, 0, 1, 1]` |

## Where is BoW Used?

1. **Sentiment Analysis:** Classifying product or movie reviews as positive (`+ve`) or negative (`-ve`).
2. **Email Classification:** Filtering emails into `spam` and `not spam`.
3. **News Classification:** Categorizing news articles into topics such as `sports`, `politics`, or `entertainment`.
4. **Document Classification:** Sorting formal records into domains like `legal`, `medical`, or `technical`.

## Advantages of BoW

* **Simple to understand:** Easy to conceptualize, implement, and debug.
* **Fast computation:** Quick to train and generate vectors without heavy hardware requirements.
* **Works well for small datasets:** Performs reliably as a baseline model when training data is limited.

## Disadvantages of BoW

1. **High-dimensional sparse vectors:** On large real-world datasets (such as e-commerce product reviews like **Flipkart**), the vocabulary grows to tens of thousands of unique words. Each document vector becomes huge and mostly filled with zeros (`0`s), increasing memory usage and slowing down models.
2. **Ignores word order:** Sequence and sentence structure are completely lost.
   * *Example:* `"dog bites man"` and `"man bites dog"` share the vocabulary `[dog, bites, man]` and produce the exact same BoW vector `[1, 1, 1]`, despite having opposite meanings.
3. **Cannot understand context or semantics:** Polysemous words (same spelling, different meanings) and synonyms are not distinguished.
   * *Example:* `"apple is a fruit"` and `"apple is a company"` both represent `apple` identically (`1`) without knowing whether it refers to a fruit or a tech brand.
   * *Solution:* To overcome these limitations, advanced techniques like **TF-IDF** (for word importance) and **Word Embeddings** (such as Word2Vec, GloVe, or Transformers for semantic context) are used.

## Implementation Technique: Count Vectorizer

### What is Count Vectorizer?
* A popular utility (such as `CountVectorizer` in Python's `scikit-learn`) that automates converting a collection of text documents into a matrix of token counts.

### How It Works
1. **Tokenization:** Splits each document into individual words (tokens) and lowercases text by default.
2. **Vocabulary Building:** Identifies all unique words across the corpus and assigns each word a column index.
3. **Encoding / Counting:** Counts how many times each vocabulary word occurs in each document to produce a document-term matrix.

### Usage
* Commonly used as the feature extraction step before feeding text data into traditional classifiers like **Naive Bayes**, **Logistic Regression**, or **Support Vector Machines (SVM)**.
* Supports useful parameters like `stop_words` (to filter filler words), `ngram_range` (to capture short phrases like bigrams), and `max_features` (to cap vocabulary size).

### Downsides
* **Equal weighting of common words:** Gives high counts to frequent filler words (`the`, `is`, `and`) unless explicitly filtered out.
* **Out-of-Vocabulary (OOV) issue:** Any new word encountered during testing that was not seen during training is completely ignored.
* **Memory overhead:** Produces large sparse matrices when `max_features` is not restricted on large corpora.

## Live App

[Bag of Words (Streamlit)]([https://nycairbnbprices-ythat8baubwgohpv7ze7xp.streamlit.app](https://f7s6ywpdt2shzaote8bhcg.streamlit.app)
