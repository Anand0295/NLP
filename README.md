# NLP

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
    A[Raw Text Data] -->|Remove noise & lowercase| B

    subgraph TP [Text Preprocessing]
        direction TB
        B(1. Text Cleaning) -->|Split into units| C(2. Tokenization)
        C -->|Reduce to base form| D(3. Stemming & Lemmatization)
    end

    D --> E{Feature Extraction}

    subgraph TR [Text Representation]
        direction TB
        F[4. BoW - Bag of Words]
        G[5. TF-IDF]
        H[6. Word Embeddings]
    end

    E -->|Word counts| F
    E -->|Weighted importance| G
    E -->|Semantic dense vectors| H

    F --> I([ML / DL Model])
    G --> I
    H --> I
```

### Text Preprocessing Techniques

#### 1. Text Cleaning

* Removes noise such as HTML tags, URLs, punctuation, extra spaces, and stop words, while standardizing casing (e.g., lowercasing).
* **Example:** `"<p>The Phone is GOOD!!!</p>"` $\rightarrow$ `"phone good"`

#### 2. Tokenization

* Breaks cleaned text into smaller, individual units called **tokens** (words, subwords, characters, or sentences).
* **Example:** `"the phone is good"` $\rightarrow$ `["the", "phone", "is", "good"]`

#### 3. Stemming & Lemmatization

* Reduces words to their base or dictionary root form so variations are grouped together.
* **Example:** `["running", "better", "studies"]` $\rightarrow$ `["run", "good", "study"]`

### Text Representation Techniques

#### 4. BoW (Bag of Words)

* Converts text into simple numerical vectors by counting how many times each word appears in a document, ignoring grammar and word order.
* **Example:** `"the phone is good"` (Vocab: `[the, phone, is, good, camera]`) $\rightarrow$ `[1, 1, 1, 1, 0]`

#### 5. TF-IDF (Term Frequency – Inverse Document Frequency)

* Weights words based on how frequently they appear in a single document compared to how rare they are across the entire dataset, highlighting important keywords.
* **Example:** `"the phone is good"` $\rightarrow$ `[0, 0.15, 0, 0]` *(unique word `phone` gets high weight, common words get `0`)*

#### 6. Word Embeddings

* Maps words into dense, continuous numerical vectors that capture semantic meaning, context, and relationships between similar words (e.g., Word2Vec, GloVe, BERT).
* **Example:** `"phone"` $\rightarrow$ `[0.24, -0.81, 0.53, 0.12, ...]` *(similar words like `"mobile"` have nearby vectors)*

## Live App

- **Bag of Words Visualizer:** https://f7s6ywpdt2shzaote8bhcg.streamlit.app/
- **Text Cleaning App:** https://9sig99flcm4qdp2r5qkkq3.streamlit.app/
