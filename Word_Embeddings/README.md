# The Word Order Problem

## The Word Order Problem in Bag of Words (BoW)

Standard Bag of Words (BoW) treats a document as an unordered collection of single words. Because it ignores sequence and word position, sentences with completely opposite meanings can produce identical numerical vectors.

### Example:
* **Sentence 1:** `dog bites man`
* **Sentence 2:** `man bites dog`

Using standard single-word BoW (`[dog, bites, man]`):

| Document | `dog` | `bites` | `man` | BoW Vector |
| :--- | :---: | :---: | :---: | :---: |
| **Sentence 1:** `dog bites man` | `1` | `1` | `1` | `[1, 1, 1]` |
| **Sentence 2:** `man bites dog` | `1` | `1` | `1` | `[1, 1, 1]` |

**Problem:** Both sentences map to `[1, 1, 1]`. The model cannot tell who bit whom. **N-grams** solve this by grouping $N$ consecutive words together to preserve local word order.

---

## What are N-Grams?

An **N-gram** is a contiguous sequence of $N$ items (usually words) extracted from a given text or speech sample.

### Formula for Number of N-Grams
For a sentence containing $W$ words, the total number of N-grams generated is:

$$
\text{Total N-Grams} = W - N + 1
$$

### Quick Walkthrough Example
Consider the sentence: **`I love machine learning`** ($W = 4$ words)

* **$N = 1$ (Unigram):** `["I", "love", "machine", "learning"]` ($4 - 1 + 1 = 4$ tokens)
* **$N = 2$ (Bigram):** `["I love", "love machine", "machine learning"]` ($4 - 2 + 1 = 3$ tokens)
* **$N = 3$ (Trigram):** `["I love machine", "love machine learning"]` ($4 - 3 + 1 = 2$ tokens)

---

## Types of N-Grams with Example Tables

Using the two contrasting sentences from the whiteboard:
* **Doc 1:** `dog bites man`
* **Doc 2:** `man bites dog`

### A. Unigram ($N = 1$)
Considers **1 word at a time** (equivalent to standard Bag of Words). It captures word presence but loses word order.

* **Extracted Vocabulary:** `["dog", "bites", "man"]`

| Document | `dog` | `bites` | `man` | Unigram Vector |
| :--- | :---: | :---: | :---: | :---: |
| **Doc 1:** `dog bites man` | `1` | `1` | `1` | `[1, 1, 1]` |
| **Doc 2:** `man bites dog` | `1` | `1` | `1` | `[1, 1, 1]` |

### B. Bigram ($N = 2$)
Considers **2 consecutive words** at a time. Captures immediate word pairs and resolves simple word-order ambiguity.

* **Extracted Vocabulary:** `["dog bites", "bites man", "man bites", "bites dog"]`

| Document | `dog bites` | `bites man` | `man bites` | `bites dog` | Bigram Vector |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Doc 1:** `dog bites man` | `1` | `1` | `0` | `0` | `[1, 1, 0, 0]` |
| **Doc 2:** `man bites dog` | `0` | `0` | `1` | `1` | `[0, 0, 1, 1]` |

*Result:* `[1, 1, 0, 0]` vs. `[0, 0, 1, 1]` — the two sentences are now clearly distinguishable!

### C. Trigram ($N = 3$)
Considers **3 consecutive words** at a time. Captures longer phrases and stronger local context.

* **Extracted Vocabulary:** `["dog bites man", "man bites dog"]`

| Document | `dog bites man` | `man bites dog` | Trigram Vector |
| :--- | :---: | :---: | :---: |
| **Doc 1:** `dog bites man` | `1` | `0` | `[1, 0]` |
| **Doc 2:** `man bites dog` | `0` | `1` | `[0, 1]` |

### D. $N$-Number of Grams (General $N$-Gram)
Considers **$N$ consecutive words** at a time (e.g., 4-grams, 5-grams, or a combined range like `ngram_range=(1, 3)`).
* Larger $N$ captures longer syntactic patterns and exact phrase matches.
* As $N$ increases, the vocabulary explodes and vectors become mostly zeros.

---

## Where Are N-Grams Used? 

1. **Sentence Formation & Next-Word Prediction:** Autocomplete keyboards and predictive text systems suggest the next word based on the previous $N-1$ words (e.g., typing `"machine"` suggests `"learning"`).
2. **Document Formation & Plagiarism Detection:** Comparing overlapping trigrams or 4-grams across documents to detect copied sentences or near-duplicate text.
3. **Text Classification & Sentiment Analysis:** Capturing crucial two-word phrases like `"not good"` (bigram) instead of misclassifying `"good"` (unigram) as positive.
4. **Spelling Correction & Speech Recognition:** Resolving homophones based on neighboring context (e.g., `"ice cream"` vs. `"I scream"`).

---

## Advantages of N-Grams

* **Preserves Local Word Order:** Fixes the major weakness of unigram BoW by keeping adjacent words together (`"dog bites"` $\neq$ `"man bites"`).
* **Improves Text Classification:** Captures key phrases and negations (`"not happy"`, `"very bad"`), boosting classifier accuracy without needing deep neural networks.
* **Simple & Fast to Implement:** Easy to generate using tools like `CountVectorizer(ngram_range=(1, 2))` or `TfidfVectorizer`.

---

## Disadvantages of N-Grams

### 1. Huge Vocabulary Explosion
Combining every possible pair or triplet of words dramatically increases the number of unique features.
* *Example:* With just 2 short sentences (`"dog bites man"` and `"man bites dog"`), unigrams needed **3** features, whereas bigrams immediately jumped to **4** features (`dog bites`, `bites man`, `man bites`, `bites dog`). On a real dataset of 10,000 words, bigrams can easily create hundreds of thousands of features.

### 2. Sparse Matrix Problem (and Dense Matrix Solution)

#### What is a Sparse Matrix?
A **sparse matrix** is a matrix in which **most of the elements are zero (`0`)** and only a very small fraction of elements are non-zero. Because each document only contains a tiny subset of all possible N-grams in the vocabulary, N-gram representations produce massive sparse matrices that waste memory and slow down computation.

* **Tiny Sparse Matrix Example (from our Bigram table):**

| Document | `dog bites` | `bites man` | `man bites` | `bites dog` |
| :--- | :---: | :---: | :---: | :---: |
| Doc 1 | 1 | 1 | 0 | 0 |
| Doc 2 | 0 | 0 | 1 | 1 |

Here, 50% of the entries are `0`. With a 50,000-bigram vocabulary, a 10-word sentence will have **49,991 zeros** and only **9 ones**.

#### Dense Matrix (The Solution)
To overcome sparse matrix bloat, modern NLP uses **Word Embeddings** (such as Word2Vec, GloVe, or BERT) to represent text as a **dense matrix**—a compact matrix where **almost all elements are non-zero floating-point numbers** packed into fixed, low-dimensional vectors (e.g., 100 or 300 dimensions instead of 50,000).

* **Tiny Dense Matrix Example (representing the same 2 documents):**

| Document | Dimension 1 | Dimension 2 | Dimension 3 |
| :--- | :---: | :---: | :---: |
| Doc 1 | 0.42 | -0.18 | 0.75 |
| Doc 2 | -0.31 | 0.64 | 0.19 |

Every position holds meaningful, continuous numerical information without wasting space on zeros.

### 3. No Semantic Meaning (Out-of-Vocabulary & Synonym Blindness)
N-grams rely purely on exact string matching and do not understand that different words can share the same meaning.
* *Example:* The bigram `"dog bites"` has zero similarity to `"hound attacks"` or `"puppy nips"`—the model treats them as completely unrelated features.
* *Solution:* **Word Embeddings** map semantically similar words and phrases close together in continuous vector space, solving both sparsity and semantic blindness.
