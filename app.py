import streamlit as st
import joblib
import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer


# Download required NLP files
nltk.download("stopwords")
nltk.download("wordnet")


# Load saved model and TF-IDF
model = joblib.load("svm_model.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")


# Text preprocessing
stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()


def preprocess_text(text):

    text = text.lower()

    text = re.sub(r"http\S+|www\S+", "", text)

    text = re.sub(r"[^a-zA-Z\s]", "", text)

    text = re.sub(r"\s+", " ", text).strip()

    words = text.split()

    words = [
        lemmatizer.lemmatize(word)
        for word in words
        if word not in stop_words
    ]

    return " ".join(words)


# App title
st.title("AI Security Incident Classification")

st.write(
    "Enter an AI incident description to predict its attack category."
)


# User input
user_input = st.text_area(
    "Enter Incident Summary:"
)


if st.button("Predict"):

    if user_input:

        clean_text = preprocess_text(user_input)

        vector = tfidf.transform([clean_text])

        prediction = model.predict(vector)

        st.success(
            f"Predicted Attack Type: {prediction[0]}"
        )

    else:
        st.warning("Please enter some text.")
