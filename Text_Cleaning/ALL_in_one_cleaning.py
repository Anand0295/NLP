# lowercasing,remove punctuations,numbers,stopwords,contractions,html tags,urls

# import nltk
from nltk.corpus import stopwords
import contractions
import re
import streamlit as st

# nltk.download('stopwords')

stop_words = set(stopwords.words("english"))


def clean_text(text):
    # step1: lowercasing
    text = text.lower()

    # step 2: removing punctuations and numbers
    text = re.sub(r"[^a-zA-Z\s]", " ", text)

    # step3: Expand contractions
    text = contractions.fix(text)

    # step4: Removing whitespace
    text = re.sub(r"\s+", " ", text)

    # step5: Removing HTML tags
    text = re.sub(r"<.*?>", "", text)

    # step6: Removing URLs
    text = re.sub(r"http\S+|www\S+|@\S+", "", text)

    return text


def remove_stopwords(text):
    words = text.lower().split()
    filtered_words = [word for word in words if word not in stop_words]
    return words, filtered_words


# setting my page configuration

st.set_page_config(page_title="NLP Text cleaner", page_icon="🧠", layout="wide")
st.title("NLP Text cleaning and stopword removal app")
st.write("Enter raw text below to clean it and remove stopwords")

user_input = st.text_area("Enter your text here:")

if st.button("Process text"):
    cleaned_text = clean_text(user_input)
    original_words, filtered_words = remove_stopwords(cleaned_text)

    st.subheader("Original Text")
    st.write(user_input)

    st.subheader("Cleaned Text")
    st.write(cleaned_text)

    st.subheader("Words before removing the stopwords")
    st.write(original_words)

    st.subheader("words after removing the stopwords")
    st.write(filtered_words)
