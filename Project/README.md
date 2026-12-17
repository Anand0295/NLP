# Twitter Sentiment Analysis Project

## About Dataset

The **Twitter Sentiment Analysis Dataset** contains 1,600,000 (16 lakh) tweets along with user metadata and sentiment labels. It is one of the most widely used large-scale datasets for learning and applying Natural Language Processing (NLP), text mining, sentiment analysis, and supervised machine learning techniques.

The dataset provides essential tweet attributes, including the unique tweet ID, username, raw tweet text, and sentiment target label. These variables allow analysts, data scientists, and NLP practitioners to explore public opinion, identify emotional patterns in social media conversations, and build models that automatically classify the sentiment of text.

This dataset is particularly suitable for binary sentiment classification tasks using traditional machine learning algorithms (such as Logistic Regression, Naive Bayes, or Linear SVM with TF-IDF) as well as deep learning and transformer-based models (such as LSTMs, BiLSTMs, or BERT).

## Dataset Features

* **Index (Unnamed):** Sequential row index assigned to each record in the dataset.

* **Id:** Unique identifier assigned to each tweet.

* **User:** Twitter username/handle of the user who posted the tweet.

* **text:** The raw text content of the tweet (may include `@mentions`, punctuation, slang, and informal language).

* **target:** The sentiment label assigned to the tweet (e.g., `0` for negative sentiment, `4` for positive sentiment, or `1` if remapped to binary format during preprocessing).

## Sample Data

| Index | Id | User | text | target | 
| ----- | ----- | ----- | ----- | ----- | 
| 0 | 1467810672 | scotthamilton | is upset that he can't update his Facebook by texting it... and might cry as a result  School today also. Blah! | 0 | 
| 1 | 1467810917 | mattycus | @Kenichan I dived many times for the ball. Managed to save 50%  The rest go out of bounds | 0 | 
| 2 | 1467811184 | ElleCTF | my whole body feels itchy and like its on fire | 0 | 
| 3 | 1467811193 | Karoli | @nationwideclass no, it's not behaving at all. i'm mad. why am i here? because I can't see you all over there. | 0 | 
| 4 | 1467811372 | joy_wolf | @Kwesidei not the whole crew | 0 | 

## Potential Applications

This dataset can be used for a variety of Data Science, NLP, and Machine Learning projects, including:

* Exploratory Data Analysis (EDA) on Text Data

* Sentiment Analysis & Opinion Mining

* Natural Language Processing (NLP)

* Text Preprocessing & Cleaning Pipelines

* Supervised Machine Learning & Deep Learning

* Brand & Social Media Monitoring

* Feature Extraction (Bag of Words, TF-IDF, Word Embeddings)

* Data Visualization (Word Clouds, N-gram Frequency Plots)

* Transformer Fine-Tuning (BERT, RoBERTa, DistilBERT)

## Learning Objectives

By working with this dataset, practitioners can learn how to:

* Load, explore, and manage large-scale structured text datasets (1.6M rows).

* Perform text cleaning and preprocessing (removing `@mentions`, URLs, special characters, stop words, lowercasing, tokenization, and stemming/lemmatization).

* Analyze class distribution, tweet length distributions, and frequent words/phrases.

* Convert raw text into numerical representations using techniques like TF-IDF or word embeddings.

* Build and train sentiment classification models using Python libraries such as `scikit-learn`, `TensorFlow`, or `PyTorch`.

* Evaluate model performance using metrics such as Accuracy, Precision, Recall, F1-Score, and Confusion Matrices.

* Generate actionable insights from large-scale social media data.

## Dataset Characteristics

* **Number of Records:** 1,600,000 (16 Lakhs)

* **Number of Features:** 4 main features (`Id`, `User`, `text`, `target`) + row index

* **File Format:** CSV

* **Data Type:** Structured Tabular & Unstructured Text Data

* **Domain:** Social Media Analytics & Natural Language Processing (NLP)

This dataset is ideal for beginners learning NLP and text classification as well as professionals looking to demonstrate scalable machine learning workflows, sentiment modeling, and social media analytics using Python.

## Live App

* [LiveApp](https://twittersentimentanalysis-hmdryrrvcgquvrmzju3ezy.streamlit.app)
