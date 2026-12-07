# Tokenization

## What is Tokenization?

* Process of breaking down a raw string of text into smaller, individual units called **tokens** (words, subwords, characters, punctuation, or sentences).
* Fundamental preprocessing step in NLP that helps models analyze and understand the structure of text data.

## Why We Use Tokenization?

* **Prepares Text for Analysis:** Converts unstructured text into discrete units for easier manipulation and frequency counting.
* **Enables Downstream NLP Tasks:** Essential foundation for sentiment analysis, text classification, and machine learning model training.
* **Standardizes Representation:** Provides a consistent way to represent different languages and messy text formats.
* **Handles Out-of-Vocabulary (OOV) Words:** Subword and character techniques allow models to process unseen or compound words.

## Tokenization Techniques & Tools Comparison

| Technique / Tool | Granularity | How It Splits | Best Use Case | Key Limitation |
| :--- | :--- | :--- | :--- | :--- |
| **Split (`str.split()`)** | Word-level | Whitespace only | Quick, simple baseline scripts | Fails to separate punctuation, emojis, or attached numbers (`"amazing!"`, `"love1"`). |
| **Word Tokenization (`nltk.word_tokenize`)** | Word-level | Whitespace + punctuation rules (`punkt`) | Smaller tasks, learning, and research | Struggles with attached emojis/numbers (`"phone😂"`, `"love1"`) and unseen words. |
| **Sentence Tokenization (`sent_tokenize`)** | Sentence-level | Sentence boundary punctuation rules | Document segmentation & summarization | Can misread abbreviations or missing spaces after periods. |
| **Character Tokenization (`list(text)`)** | Character-level | Every individual character (including spaces) | Fine-grained analysis, noisy text, specific scripts | Produces very long sequences and loses word-level semantic meaning. |
| **BPE (Byte Pair Encoding / GPT-2)** | Subword-level | Merges most frequent character/subword pairs | Modern LLMs & transformers (vocab size: `50,257`) | Splits rare/long words into fragments (`"unstructured"` $\rightarrow$ `['Ġun', 'struct', 'ured']`). |
| **WordPiece (BERT)** | Subword-level | Likelihood-based subword merging | Transformer encoders (`bert-base-uncased`) | Vocabulary-bound to pre-trained subword units. |
| **spaCy Tokenizer (`en_core_web_sm`)** | Word & Sentence | Rule-based + statistical pipeline (`doc.sents`) | Production & real-time large-scale data | Requires downloading language models; slightly heavier setup than NLTK. |

## How Each Technique Works

### 1. Split Tokenization (`text.split()`)
* Splits text strictly wherever whitespace occurs.
* Fast and built into Python, but leaves punctuation, hashtags, URLs, and emojis glued to words.

### 2. Word Tokenization (`nltk.word_tokenize`)
* Uses NLTK's pre-trained `punkt` / `punkt_tab` lookup tables to separate words from punctuation marks.
* Better than `.split()` for standard punctuation (`"absolutely!!!"` $\rightarrow$ `['absolutely', '!', '!', '!']`), though best suited for smaller research/learning tasks.

### 3. Sentence Tokenization (`nltk.sent_tokenize` / `spacy` `doc.sents`)
* Divides paragraphs into individual sentences using punctuation delimiters and boundary rules.
* **NLTK** relies on `punkt` rule tables, while **spaCy** (`en_core_web_sm`) handles real-time, large-scale text with smart handling of emojis, URLs, and social media noise.

### 4. Character Tokenization (`list(text)`)
* Treats every single character—including spaces—as an individual token.
* Eliminates unknown-word issues completely but forces models to learn spelling from scratch over much longer sequences.

### 5. Subword Tokenization (BPE & WordPiece)
* **BPE (Byte Pair Encoding):** Starts with individual characters and iteratively merges the most frequent adjacent pairs (used by **GPT-2**, where `Ġ` represents a leading space).
* **WordPiece:** Similar subword approach used by **BERT** (`bert-base-uncased`) to balance vocabulary size with the ability to represent rare or complex words.

## Downsides of Tokenization

* **Naive Whitespace Splitting:** Using `.split()` leaves punctuation, emojis, and numbers attached to words (`"6hours."`, `"phone😂"`), inflating vocabulary size with duplicate meanings.
* **Missing Spaces After Punctuation:** Poorly formatted text (e.g., `"tasks.Are"`) can cause sentence tokenizers to merge two distinct sentences into one.
* **Subword Fragmentation & Artifacts:** BPE splits unfamiliar words into multiple pieces and adds special space markers (`Ġ`), which can look confusing if inspected directly without decoding.
* **Loss of Context in Character Tokenization:** Breaking text into single letters strips away word-level semantics and dramatically increases sequence length and compute cost.
