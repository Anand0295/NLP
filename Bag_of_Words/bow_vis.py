import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import CountVectorizer

st.title("Bag of Words Visualizer")

raw_text = st.text_area(
    "Enter sentences (one per line)",
    placeholder="The phone is good\nThe camera is good",
    height=150,
)

if st.button("Generate BoW"):
    sentences = [line.strip() for line in raw_text.splitlines() if line.strip()]

    if not sentences:
        st.warning("Please enter at least one non-empty sentence.")
    else:
        try:
            vectorizer = CountVectorizer()
            matrix = vectorizer.fit_transform(sentences)
            df = pd.DataFrame(
                matrix.toarray(),
                columns=vectorizer.get_feature_names_out(),
                index=[f"Doc {i + 1}" for i in range(len(sentences))],
            )
            st.dataframe(df, use_container_width=True)
            st.caption(f"Vocabulary size: {len(df.columns)} | Documents: {len(df)}")
        except ValueError as e:
            st.error(f"Could not build vocabulary: {e}")
