# NLP Preprocessing Pipeline — Overview

## What is NLP?

* **NLP (Natural Language Processing):** A branch of Artificial Intelligence (AI) that enables computers to understand, interpret, and generate human language.
* Bridges the gap between unstructured human communication (text/speech) and structured machine processing.

## Need of NLP in AI and ML

* **Handles Unstructured Data:** Most real-world data (emails, reviews, chats, documents) is unstructured text that traditional ML models cannot process directly.
* **Automates Language Tasks:** Powers essential AI applications such as sentiment analysis, machine translation, chatbots, search engines, and text summarization.
* **Converts Text to Numbers:** Machine Learning algorithms only understand numerical vectors—NLP preprocessing transforms raw words into meaningful numerical features.

## NLP Preprocessing Pipeline

```mermaid
flowchart TD
    A[Raw Text Data] -->|Remove noise & lowercase| B(1. Text Cleaning)
    B -->|Split into units| C(2. Tokenization)
    C -->|Reduce to base form| D(3. Stemming & Lemmatization)
    D --> E{Feature Extraction}
    E -->|Word counts| F[4. BoW - Bag of Words]
    E -->|Weighted importance| G[5. TF-IDF]
    E -->|Semantic dense vectors| H[6. Word Embeddings]
    F --> I([ML / DL Model])
    G --> I
    H --> I
```

### 1. Text Cleaning

* Removes noise such as HTML tags, URLs, punctuation, extra spaces, and stop words, while standardizing casing (e.g., lowercasing).

### 2. Tokenization

* Breaks cleaned text into smaller, individual units called **tokens** (words, subwords, characters, or sentences).

### 3. Stemming & Lemmatization

* Reduces words to their base or dictionary root form so variations are grouped together (e.g., `"running"` $\rightarrow$ `"run"`).

### 4. BoW (Bag of Words)

* Converts text into simple numerical vectors by counting how many times each word appears in a document, ignoring grammar and word order.

### 5. TF-IDF (Term Frequency – Inverse Document Frequency)

* Weights words based on how frequently they appear in a single document compared to how rare they are across the entire dataset, highlighting important keywords.

### 6. Word Embeddings

* Maps words into dense, continuous numerical vectors that capture semantic meaning, context, and relationships between similar words (e.g., Word2Vec, GloVe, BERT).
