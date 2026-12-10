# TF-IDF (Term Frequency – Inverse Document Frequency)

* **TF:** Term Frequency
* **IDF:** Inverse Document Frequency
* **TF-IDF:** $\text{TF} \times \text{IDF}$ (measures the overall importance of a word)

---

## Disadvantage of Bag of Words (BoW)

In Bag of Words, all present words are given equal weight (`1`), failing to distinguish between common words and key words:

* **Vocabulary:** `[the, phone, is, good, camera]`
* **Doc 0:** `the phone is good` $\rightarrow$ `[1, 1, 1, 1, 0]`
* **Doc 1:** `the camera is good` $\rightarrow$ `[1, 0, 1, 1, 1]`

**The Problem:**
* Words with **high importance** (like `phone`, `camera`) are treated the same as common words (**less importance**).
* Common words with **less importance** (like `the`, `is`, `good`) appear frequently across documents, effectively overshadowing the important words.

---

## Term Frequency (TF)

**Definition:** The number of times a term (word) appears in a single document.

* **High TF score** $\rightarrow$ High frequency $\rightarrow$ High importance (within that document)
* **Low TF score** $\rightarrow$ Low frequency $\rightarrow$ Low importance

### Formula
$$\text{TF} = \frac{\text{Number of times a word appears in a document}}{\text{Total number of words in that document}}$$

### Example Calculation
Using the documents:
* **Doc 0:** `the phone is good` (4 words)
* **Doc 1:** `the camera is good` (4 words)

**For Doc 0 (`the phone is good`):**
* $\text{TF}(\text{the}) = \frac{1}{4} = 0.25$
* $\text{TF}(\text{phone}) = \frac{1}{4} = 0.25$
* $\text{TF}(\text{is}) = \frac{1}{4} = 0.25$
* $\text{TF}(\text{good}) = \frac{1}{4} = 0.25$
* $\text{TF}(\text{camera}) = \frac{0}{4} = 0$

**For Doc 1 (`the camera is good`):**
* $\text{TF}(\text{the}) = \frac{1}{4} = 0.25$
* $\text{TF}(\text{phone}) = \frac{0}{4} = 0$
* $\text{TF}(\text{is}) = \frac{1}{4} = 0.25$
* $\text{TF}(\text{good}) = \frac{1}{4} = 0.25$
* $\text{TF}(\text{camera}) = \frac{1}{4} = 0.25$

### Limitation of TF
In **Doc 0** (`the phone is good`), every word gets the exact same score:
* $\text{TF}(\text{the}) = 0.25$
* $\text{TF}(\text{phone}) = 0.25$
* $\text{TF}(\text{is}) = 0.25$
* $\text{TF}(\text{good}) = 0.25$

TF alone cannot tell that `phone` is more important than common filler words like `the` or `is`. This is why **IDF** is needed.

---

## Inverse Document Frequency (IDF)

**Definition:** Measures how rare or unique a word is across **all** documents in the corpus.

### Formula
$$\text{IDF}(t) = \log\left(\frac{\text{Total number of documents}}{\text{Number of documents containing word } t}\right)$$

### Example Corpus (4 Documents)
* **Doc 1:** `The phone is good`
* **Doc 2:** `The camera is good`
* **Doc 3:** `The battery is good`
* **Doc 4:** `The charger is good`

### IDF Calculations
* $\text{IDF}(\text{phone}) = \log\left(\frac{4}{1}\right) \approx 0.602$
* $\text{IDF}(\text{camera}) = \log\left(\frac{4}{1}\right) \approx 0.602$
* $\text{IDF}(\text{battery}) = \log\left(\frac{4}{1}\right) \approx 0.602$
* $\text{IDF}(\text{charger}) = \log\left(\frac{4}{1}\right) \approx 0.602$
* $\text{IDF}(\text{the}) = \log\left(\frac{4}{4}\right) = \log(1) = 0$
* $\text{IDF}(\text{is}) = \log\left(\frac{4}{4}\right) = \log(1) = 0$
* $\text{IDF}(\text{good}) = \log\left(\frac{4}{4}\right) = \log(1) = 0$

---

## Combining TF and IDF ($\text{TF-IDF}$)

$$\text{TF-IDF} = \text{TF} \times \text{IDF}$$

### Calculation for Doc 1: `The phone is good`

| Word | TF | IDF | TF-IDF | Importance |
| :--- | :---: | :---: | :---: | :---: |
| `the` | $0.25$ | $0$ | $0$ | Low |
| `phone` | $0.25$ | $0.602$ | $0.1505$ | **High** |
| `is` | $0.25$ | $0$ | $0$ | Low |
| `good` | $0.25$ | $0$ | $0$ | Low |

---

## Advantages & Disadvantages of TF-IDF

### Advantage
* **Captures word importance:** Assigns higher scores to unique, meaningful words (`phone`) and penalizes common words (`the`, `is`, `good`).

### Disadvantages
1. **Does not preserve word order:** Treats text as a bag of words without sequence context.
   * *Example:* `"man bites dog"` vs. `"dog bites man"` produce the same word scores despite opposite meanings.
2. **Does not capture semantic meaning (synonyms):** Treats different words with similar meanings as completely unrelated.
   * *Example:* `"He purchased a car"` vs. `"He bought an automobile"` (`purchased`/`bought` and `car`/`automobile` are treated as distinct features).
