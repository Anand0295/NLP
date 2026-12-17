from pathlib import Path
import pickle
import string
import nltk
from nltk.stem import PorterStemmer
import streamlit as st

BASE_DIR = Path(__file__).parent

st.set_page_config(
    page_icon="🕊️", page_title="Twitter Sentiment analysis", layout="wide"
)


@st.cache_resource
def setup_nltk():
    nltk.download("punkt", quiet=True)
    nltk.download("punkt_tab", quiet=True)
    return PorterStemmer()


@st.cache_resource
def load_artifacts():
    with open(BASE_DIR / "Log_model.pkl", "rb") as file:
        model = pickle.load(file)
    with open(BASE_DIR / "TF_IDF_vectorizer.pkl", "rb") as file:
        vectorizer = pickle.load(file)
    if not hasattr(model, "multi_class"):
        model.multi_class = "auto"
    return model, vectorizer


porter = setup_nltk()
model, vectorizer = load_artifacts()

st.title("Twitter Sentiment Analysis")
st.sidebar.title("Twitter Sentiment Analysis")
st.sidebar.image(str(BASE_DIR / "twitter_logo.png"), width=190)


def clean_text(text):
    text = text.lower()
    text = "".join([char for char in text if char not in string.punctuation])
    text = "".join([char for char in text if not char.isdigit()])
    words = nltk.word_tokenize(text)
    text = " ".join([porter.stem(word) for word in words])
    return text


col1, col2 = st.columns([2, 1], border=True)
text = col1.text_area("Text: ", placeholder="type something..")

if col1.button("Predict"):
    if text.strip():
        cleaned = clean_text(text)
        trans_text = vectorizer.transform([cleaned])
        pred = model.predict(trans_text)[0]
        pred_prob = model.predict_proba(trans_text)[0]
        if pred == 0:
            col2.subheader(f"Negative Sentiment: {pred_prob[0] * 100:.2f}%")
            col2.image(str(BASE_DIR / "sad_face.png"), width=150)
        elif pred == 1:
            col2.subheader(f"Positive Sentiment: {pred_prob[1] * 100:.2f}%")
            col2.image(str(BASE_DIR / "happy_face.png"), width=150)
    else:
        col1.warning("Please enter some text before clicking Predict.")
