# Text Representation in NLP

Computers cannot read text; they only understand numbers. In any Natural Language Processing (NLP) pipeline, the most important step after cleaning text is turning words and sentences into numerical vectors that a machine-learning model can process.

This guide walks continuously through the evolution of text representation—showing **why each method was invented**, **how it works step by step**, and **what problem the next method solves**:

1. **Bag of Words (BoW)** — counts how many times each word appears.
2. **N-Grams** — fixes BoW's word-order problem by grouping consecutive words.
3. **TF-IDF** — counts words *and* measures how important each word is.
4. **Word Embeddings (Word2Vec & GloVe)** — replaces sparse counting vectors with compact, dense vectors that capture real meaning and word relationships.

---

## 1. The Big Picture: One Sentence, Three Representations

Consider the sentence: **`The king rules the kingdom`**

| Feature | Bag of Words | TF-IDF | Word Embeddings |
| :--- | :--- | :--- | :--- |
| **Core Idea** | Only counts words | Counts + measures importance | Captures meaning + relationships |
| **Output** | `the = 2`, `king = 1`, `rules = 1`, `kingdom = 1` | `the = 0.03`, `king = 0.92`, `rules = 0.35`, `kingdom = 0.87` | Each word becomes a dense vector; `king` sits close to `queen`, `prince`, `princess` |
| **What It Knows** | No meaning, no importance | Importance only, no meaning | Learns meaning and finds similar words |

*(Note: The TF-IDF values above are illustrative—common words like `"the"` score very low while distinctive words like `"king"` and `"kingdom"` score high.)*

---

## 2. Bag of Words (BoW)

### What is Bag of Words?
**Bag of Words (BoW)** converts text into a vector of word counts. Only **which words appear** and **how many times** they appear matter—grammar and word order are thrown away.

Imagine tossing every word from a collection of product reviews into one big bag (`camera`, `awesome`, `good`, `terrible`, `refund`, `battery`, `love`, `bad`, `excellent`). Once shuffled inside the bag, you cannot tell the order in which they were written; you can only count what is inside.

### Step-by-Step Walkthrough: Turning a Review into a Vector

1. **Start with raw text:**
   > *"I absolutely LOVE this phone!!! 😍 The camera quality is amazing, and the battery lasts 24 hours. Worth every ₹49,999! Check it out: https://www.amazon.in #HappyCustomer"*
2. **Convert to lowercase:** Ensures `"LOVE"` and `"love"` are treated as the same word.
3. **Remove noise:** Strip emojis, punctuation (`!!!`, commas, periods), numbers/prices, URLs, hashtags, and common filler words (`i`, `this`, `the`, `is`, `and`, `every`, `it`, `check`, `out`).
4. **Keep meaningful tokens:**
   `["absolutely", "love", "phone", "camera", "quality", "amazing", "battery", "lasts", "hours", "worth"]`
5. **Build the vocabulary** (each unique word gets a fixed index position):

| Index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Word** | `absolutely` | `love` | `phone` | `camera` | `quality` | `amazing` | `battery` | `lasts` | `hours` | `worth` |

6. **Count a new sentence against the vocabulary:**
   - **New sentence:** *"I love this phone. The camera is amazing. The camera quality is amazing."*
   - **After cleaning:** `love phone camera amazing camera quality amazing`

| Word | `absolutely` | `love` | `phone` | `camera` | `quality` | `amazing` | `battery` | `lasts` | `hours` | `worth` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Count** | `0` | `1` | `1` | `2` | `1` | `2` | `0` | `0` | `0` | `0` |

- **Resulting BoW Vector:** `[0, 1, 1, 2, 1, 2, 0, 0, 0, 0]`

### Where is BoW Used?
- **Sentiment Analysis:** Predicting whether a review is positive or negative.
- **Spam Detection:** Classifying emails as Spam or Not Spam.
- **News Classification:** Sorting articles into Sports, Politics, Business, or Technology.
- **Document Classification:** Categorizing legal, medical, and financial documents.

### Advantages of BoW
- Simple to understand and fast to compute.
- Works well on small datasets.
- Easy to feed into traditional machine-learning algorithms.

### Disadvantages of BoW
1. **Ignores Word Order** *(explored next)* — `"dog bites man"` and `"man bites dog"` look identical.
2. **Ignores Context** — `"Apple is a fruit"` and `"Apple launched a new iPhone"` treat `"Apple"` as the exact same word.
3. **High Dimensionality & Sparsity** — If a dataset has 50,000 unique words, every review becomes a 50,000-column vector filled almost entirely with zeros.

---

## 3. The Word Order Problem & N-Grams

### The Word Order Problem in BoW
Standard Bag of Words treats a document as an unordered collection of single words. Because it ignores sequence and word position, sentences with completely opposite meanings produce identical numerical vectors.

- **Sentence 1:** `dog bites man`
- **Sentence 2:** `man bites dog`

| Document | `dog` | `bites` | `man` | BoW Vector |
| :--- | :---: | :---: | :---: | :---: |
| **Sentence 1:** `dog bites man` | `1` | `1` | `1` | `[1, 1, 1]` |
| **Sentence 2:** `man bites dog` | `1` | `1` | `1` | `[1, 1, 1]` |

**Problem:** Both sentences map to `[1, 1, 1]`. The model cannot tell who bit whom. **N-grams** solve this by grouping $N$ consecutive words together to preserve local word order.

### What are N-Grams?
An **N-gram** is a contiguous sequence of $N$ items (usually words) extracted from a given text or speech sample.

#### Formula for Number of N-Grams
For a sentence containing $W$ words, the total number of N-grams generated is:
$$\text{Total N-Grams} = W - N + 1$$

#### Quick Walkthrough Example
Consider the sentence: **`I love machine learning`** ($W = 4$ words)

- **$N = 1$ (Unigram):** `["I", "love", "machine", "learning"]` ($4 - 1 + 1 = 4$ tokens)
- **$N = 2$ (Bigram):** `["I love", "love machine", "machine learning"]` ($4 - 2 + 1 = 3$ tokens)
- **$N = 3$ (Trigram):** `["I love machine", "love machine learning"]` ($4 - 3 + 1 = 2$ tokens)

### Types of N-Grams with Example Tables
Using our two contrasting sentences:
- **Doc 1:** `dog bites man`
- **Doc 2:** `man bites dog`

#### A. Unigram ($N = 1$)
Considers **1 word at a time** (equivalent to standard Bag of Words). Captures word presence but loses word order.
- **Vocabulary:** `["dog", "bites", "man"]`

| Document | `dog` | `bites` | `man` | Unigram Vector |
| :--- | :---: | :---: | :---: | :---: |
| **Doc 1:** `dog bites man` | `1` | `1` | `1` | `[1, 1, 1]` |
| **Doc 2:** `man bites dog` | `1` | `1` | `1` | `[1, 1, 1]` |

#### B. Bigram ($N = 2$)
Considers **2 consecutive words** at a time. Captures immediate word pairs and resolves word-order ambiguity.
- **Vocabulary:** `["dog bites", "bites man", "man bites", "bites dog"]`

| Document | `dog bites` | `bites man` | `man bites` | `bites dog` | Bigram Vector |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Doc 1:** `dog bites man` | `1` | `1` | `0` | `0` | `[1, 1, 0, 0]` |
| **Doc 2:** `man bites dog` | `0` | `0` | `1` | `1` | `[0, 0, 1, 1]` |

*Result:* `[1, 1, 0, 0]` vs. `[0, 0, 1, 1]` — the two sentences are now clearly distinguishable!

#### C. Trigram ($N = 3$)
Considers **3 consecutive words** at a time. Captures longer phrases and stronger local context.
- **Vocabulary:** `["dog bites man", "man bites dog"]`

| Document | `dog bites man` | `man bites dog` | Trigram Vector |
| :--- | :---: | :---: | :---: |
| **Doc 1:** `dog bites man` | `1` | `0` | `[1, 0]` |
| **Doc 2:** `man bites dog` | `0` | `1` | `[0, 1]` |

#### D. General $N$-Gram
Considers **$N$ consecutive words** at a time (e.g., 4-grams, 5-grams, or a combined range of unigrams through trigrams). Larger $N$ captures exact phrase matches, but vocabulary size explodes and vectors become mostly zeros.

### Where Are N-Grams Used?
1. **Next-Word Prediction:** Autocomplete keyboards suggest the next word based on the previous $N - 1$ words (e.g., typing `"machine"` suggests `"learning"`).
2. **Plagiarism Detection:** Comparing overlapping trigrams or 4-grams across documents to spot copied sentences.
3. **Sentiment Analysis:** Preserving crucial phrases like `"not good"` instead of misclassifying `"good"` as positive.
4. **Spelling Correction & Speech Recognition:** Resolving homophones using neighboring context (e.g., `"ice cream"` vs. `"I scream"`).

### Advantages & Disadvantages of N-Grams
- **Advantages:** Preserves local word order, improves text classification accuracy (especially negations), and is simple and fast to build.
- **Disadvantages:**
  1. **Huge Vocabulary Explosion:** Even on our 2 tiny sentences, unigrams needed 3 features while bigrams jumped to 4. On 10,000 words, bigrams can easily produce hundreds of thousands of features.
  2. **Sparse Matrix Problem:** Almost every entry in the matrix is zero (`0`), wasting memory and slowing computation.
  3. **No Semantic Meaning:** `"dog bites"` has zero similarity to `"hound attacks"` or `"puppy nips"`.

---

## 4. TF-IDF (Term Frequency – Inverse Document Frequency)

### Why Do We Need TF-IDF?
Even when counting words accurately, BoW treats every word as equally important:

| Sentence | `the` | `phone` | `is` | `good` | `camera` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `the phone is good` | `1` | `1` | `1` | `1` | `0` |
| `the camera is good` | `1` | `0` | `1` | `1` | `1` |

Common words (`"the"`, `"is"`, `"good"`) appear everywhere and get the same count as meaningful words (`"phone"`, `"camera"`). **TF-IDF** assigns a numerical score that boosts **important, distinctive words** and down-weights **common words**.

### Component 1: TF (Term Frequency)
Measures how often a word appears inside a single document. Higher frequency gives a higher TF score.

$$\text{TF}(t, d) = \frac{\text{Number of times term } t \text{ appears in document } d}{\text{Total number of words in document } d}$$

**Example** — Document 1: `"phone camera camera battery battery battery"` (6 words total):

| Word | Count | Calculation | TF |
| :--- | :---: | :---: | :---: |
| `phone` | `1` | $1 / 6$ | `0.167` |
| `camera` | `2` | $2 / 6$ | `0.333` |
| `battery` | `3` | $3 / 6$ | `0.500` |

*Limitation of TF alone:* In `"the phone is good"`, every word appears once, so `"the"` gets the exact same TF (`0.25`) as `"phone"`. We need to look across *all* documents to separate them—that is the job of **IDF**.

### Component 2: IDF (Inverse Document Frequency)
Measures how rare or unique a word is across the entire collection of documents. Rare words get a higher IDF; common words get a lower IDF.

$$\text{IDF}(t) = \log\left(\frac{N}{\text{DF}(t)}\right)$$

- $N$ = total number of documents
- $\text{DF}(t)$ = number of documents containing term $t$

**Example ($N = 4$ documents):**
- Doc 1: `the phone is good`
- Doc 2: `the camera is good`
- Doc 3: `the battery is good`
- Doc 4: `the charger is good`

| Word | Document Frequency (DF) | Calculation (base-10 $\log$) | IDF |
| :--- | :---: | :---: | :---: |
| `the`, `is`, `good` | `4` | $\log(4/4) = \log(1)$ | `0.000` |
| `phone`, `camera`, `battery`, `charger` | `1` | $\log(4/1) = \log(4)$ | `0.602` |

### Putting It Together: $\text{TF} \times \text{IDF}$
$$\text{TF-IDF}(t, d) = \text{TF}(t, d) \times \text{IDF}(t)$$

**Worked example — Document 1 (`"the phone is good"`):**

| Word | TF | IDF | TF-IDF | Importance |
| :--- | :---: | :---: | :---: | :--- |
| `the` | `0.25` | `0.000` | `0.0000` | Very low |
| `phone` | `0.25` | `0.602` | `0.1505` | **High** |
| `is` | `0.25` | `0.000` | `0.0000` | Very low |
| `good` | `0.25` | `0.000` | `0.0000` | Very low |

#### How to Interpret TF and IDF Together
| TF | IDF | TF-IDF | Meaning |
| :---: | :---: | :---: | :--- |
| High | High | **High** | Important keyword for this document |
| High | Low | **Low** | Common word appearing across many documents |
| Low | High | **Low** | Rare word, mentioned only briefly here |
| Low | Low | **Very Low** | Common filler word with little importance |

### Where is TF-IDF Used?
- **Search Engines:** Ranking documents by query-word importance.
- **Keyword Extraction:** Pulling out the most distinctive terms in a document.
- **Topic Identification:** Finding what a document is mostly about.
- **Document Similarity:** Comparing two documents numerically.

### Advantages & Disadvantages of TF-IDF
- **Advantages:** Highlights important words, suppresses common words, simple, fast, and improves classical ML models.
- **Disadvantages:** Still ignores **word order**, ignores **synonyms and meaning** (`"purchased a car"` vs. `"bought an automobile"`), and still produces massive **sparse matrices**.

---

## 5. Sparse Matrix vs. Dense Matrix (The Bridge to Word Embeddings)

### What is a Sparse Matrix?
A **sparse matrix** is a matrix where **almost all elements are zero (`0`)** and only a tiny fraction are non-zero. Both **BoW**, **N-grams**, and **TF-IDF** create sparse matrices:

$$\begin{bmatrix}
0 & 0 & 0 & 0.1505 & 0 & 0 & 0 \\
0.1505 & 0 & 0 & 0 & 0 & 0 & 0 \\
0 & 0 & 0.1505 & 0 & 0 & 0 & 0 \\
0 & 0 & 0 & 0 & 0 & 0 & 0.1505
\end{bmatrix}$$

With a 50,000-word vocabulary, a 10-word sentence produces **49,990 zeros** and only **10 non-zero values**.

### What is a Dense Matrix?
A **dense matrix** packs meaning into compact, fixed-length vectors where **almost every element is a non-zero floating-point number**:

$$\begin{bmatrix}
0.42 & -0.18 & 0.75 \\
-0.31 & 0.64 & 0.19
\end{bmatrix}$$

| Sparse Matrix (BoW / N-Grams / TF-IDF) | Dense Matrix (Word Embeddings) |
| :--- | :--- |
| Mostly zeros | Mostly non-zero numbers |
| Very large vectors (vocabulary-sized) | Small, fixed-size vectors (e.g., 100–300 dims) |
| Does not capture meaning | Captures semantic meaning & relationships |
| Memory inefficient | Memory efficient |

---

## 6. Word Embeddings

### What Are Word Embeddings?
**Word Embedding** is the process of converting every word into a dense numerical vector that preserves its **semantic meaning** and **relationships with other words**.

Imagine plotting words on a map:
- **Royalty:** `king`, `queen`, `prince`, `royal`, `crown`, `monarch`, `ruler`
- **Wild Animals:** `lion`, `tiger`, `zebra`, `elephant`
- **Birds:** `eagle`, `hawk`, `dove`, `peacock`
- **Nature:** `mountain`, `tree`, `river`

Words with similar meanings land right next to each other and receive similar vectors:
- `king` $\approx$ `[0.82, 0.15, ...]`
- `queen` $\approx$ `[0.80, 0.17, ...]`
- `prince` $\approx$ `[0.76, 0.22, ...]`
- `car` (unrelated) $\approx$ `[0.15, 0.88, ...]`

Two classic algorithms create word embeddings: **Word2Vec** (Google) and **GloVe** (Stanford).

---

## 7. Word2Vec (Google)

**Word2Vec** is a shallow neural-network model developed by Google that learns dense word embeddings from **local context windows** inside sentences.

### How Word2Vec Learns Step by Step
Consider four sentences:
1. `The king rules the kingdom.`
2. `The queen rules the kingdom.`
3. `The king wears a crown.`
4. `The queen wears a crown.`

1. **Tokenize & Build Vocabulary:** Lowercase every word to form an 8-word vocabulary:
   `the (0)`, `king (1)`, `rules (2)`, `kingdom (3)`, `queen (4)`, `wears (5)`, `a (6)`, `crown (7)`.
2. **Choose Center Word & Window Size:** For a **window size of 1**, look 1 word to the left and 1 word to the right of each center word.
   - In `"the king rules the kingdom"`, the neighbors of `king` are `the` and `rules`.
3. **Create Training Pairs** using one of two architectures:

| Architecture | Input | Predicts | Best For | Speed |
| :--- | :--- | :--- | :--- | :--- |
| **Skip-gram** | Center (target) word | Surrounding context words (`king → the`, `king → rules`) | Rare words | Slower |
| **CBOW** *(Continuous Bag of Words)* | Surrounding context words (`(the, rules)`) | Center (target) word (`king`) | Frequent words | Faster |

4. **One-Hot Encode & Train a 3-Layer Neural Network:**
   - **Input Layer** (8 neurons): receives the one-hot vector of a word (e.g., `king = [0, 1, 0, 0, 0, 0, 0, 0]`).
   - **Hidden / Embedding Layer** (e.g., 3 neurons): multiplying the one-hot vector by weight matrix $W_1$ ($8 \times 3$) selects that word's dense embedding row.
   - **Output Layer** (8 neurons): multiplies the embedding by weight matrix $W_2$ ($3 \times 8$) and applies **Softmax** to output probabilities across the vocabulary.
   - Whenever the model guesses the wrong neighbor word, its weights are adjusted. After many rounds over billions of sentences, the network gets accurate.
5. **Keep the Learned Embeddings:**
   Discard the prediction layer and keep the rows of weight matrix $W_1$. Every row is now a rich, dense word vector where words appearing in similar contexts end up close together.

### How Word2Vec Measures Similarity: Cosine Similarity
To check how similar two word vectors are, Word2Vec measures the angle $\theta$ between them using **Cosine Similarity**:

$$\text{Cosine Similarity} = \cos \theta = \frac{A \cdot B}{\|A\| \times \|B\|}$$

- **Smaller angle** $\rightarrow$ score close to **`1`** (very similar meaning, e.g., `king` and `queen`).
- **Larger angle** $\rightarrow$ score close to **`0`** (unrelated meaning, e.g., `king` and `car`).

Because embeddings encode relationships geometrically, they even support **word analogies**:
$$\text{king} - \text{man} + \text{woman} \approx \text{queen}$$

### Limitations of Word2Vec
1. **Polysemy (Multiple Meanings):** `"bank"` gets a single vector whether it means a financial bank or a river bank.
2. **No Dynamic Context:** `"Apple"` has the same vector in `"Apple is a fruit"` and `"Apple launched an iPhone"`.
3. **Out-of-Vocabulary (OOV) Words:** Words unseen during training have no vector at all.

---

## 8. GloVe (Global Vectors — Stanford)

### Why GloVe?
Word2Vec only looks at **local context windows** one sentence at a time. **GloVe (Global Vectors for Word Representation)**, developed at Stanford University, analyzes **global co-occurrence statistics**—how frequently word pairs appear together across the *entire corpus* at once.

### How GloVe Works in 4 Steps
Using the same four sentences about `king` and `queen` with window size = 1:

1. **Scan the Corpus:** List every `(center word, context word)` pair across all sentences.
2. **Count Pair Frequencies:** Sum how often each pair appears across the whole corpus (e.g., `(king, the)` appears `2` times, `(king, rules)` appears `1` time, `(king, wears)` appears `1` time).
3. **Build the Co-occurrence Matrix:**

| Center $\downarrow$ / Context $\rightarrow$ | `the` | `king` | `rules` | `kingdom` | `queen` | `wears` | `a` | `crown` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`king`** | `2` | `0` | `1` | `0` | `0` | `1` | `0` | `0` |
| **`queen`** | `2` | `0` | `1` | `0` | `0` | `1` | `0` | `0` |
| **`rules`** | `2` | `1` | `0` | `0` | `1` | `0` | `0` | `0` |
| **`kingdom`** | `2` | `0` | `0` | `0` | `0` | `0` | `0` | `0` |
| **`wears`** | `0` | `1` | `0` | `0` | `1` | `0` | `2` | `0` |
| **`a`** | `0` | `0` | `0` | `0` | `0` | `2` | `0` | `2` |
| **`crown`** | `0` | `0` | `0` | `0` | `0` | `0` | `2` | `0` |

*Notice:* `king` and `queen` share the exact same row (`the = 2, rules = 1, wears = 1`).
4. **Initialize & Train Vectors:** Start with random dense vectors for each word and iteratively adjust them using the co-occurrence matrix so that words sharing similar global patterns move close together in vector space.

### Word2Vec vs. GloVe
| Feature | Word2Vec | GloVe |
| :--- | :--- | :--- |
| **Developed By** | Google | Stanford University |
| **Information Source** | Local context windows (sentence by sentence) | Global co-occurrence counts (entire corpus) |
| **Training Input** | `(target, context)` pairs (Skip-gram / CBOW) | Word-to-word co-occurrence matrix |
| **Final Output** | One dense vector per word | One dense vector per word |

---

## 9. Quick Revision

### Master Comparison Table
| Feature | Bag of Words | N-Grams | TF-IDF | Word2Vec | GloVe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Core Idea** | Count single words | Count $N$ consecutive words | Count + weigh word importance | Neural network on local context | Global co-occurrence counts |
| **Vector Type** | Sparse | Sparse (huge) | Sparse | Dense | Dense |
| **Captures Word Order?** | No | Yes (local) | No | Inside window only | Inside window only |
| **Captures Importance?** | No | No | Yes | Implicitly | Yes (co-occurrence) |
| **Captures Meaning & Synonyms?** | No | No | No | Yes | Yes |
| **Main Limitation** | Loses order & meaning | Vocabulary explosion & sparsity | Loses order & meaning | Polysemy, OOV words | Polysemy, OOV words |

### Key Formulas to Remember
- **Total N-Grams:** $\text{Total N-Grams} = W - N + 1$
- **Term Frequency:** $\text{TF}(t, d) = \dfrac{\text{Count of } t \text{ in } d}{\text{Total words in } d}$
- **Inverse Document Frequency:** $\text{IDF}(t) = \log\left(\dfrac{N}{\text{DF}(t)}\right)$
- **TF-IDF Score:** $\text{TF-IDF}(t, d) = \text{TF}(t, d) \times \text{IDF}(t)$
- **Cosine Similarity:** $\cos \theta = \dfrac{A \cdot B}{\|A\| \times \|B\|}$
- **Word2Vec Weight Matrices:** $W_1 = V \times E$ and $W_2 = E \times V$ *(where $V$ = vocabulary size, $E$ = embedding size)*
