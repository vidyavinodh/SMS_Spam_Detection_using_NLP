import streamlit as st
import pickle
import re
import os

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
vectorizer_path = os.path.join(BASE_DIR, "../models/tfidf_vectorizer.pkl")
model_path = os.path.join(BASE_DIR, "../models/tfidf_model.pkl")

# Load saved vectorizer and model
vectorizer = pickle.load(open(vectorizer_path, "rb"))
model = pickle.load(open(model_path, "rb"))

# Preprocessing
def preprocess(text):
    text = re.sub("[^a-zA-Z]", " ", text)
    text = text.lower()
    return text

# Streamlit UI
st.title("📩 SMS Spam Detection")
input_text = st.text_area("Enter your message:")

if st.button("Predict"):
    if input_text.strip() == "":
        st.warning("Please enter a message")
    else:
        cleaned_text = preprocess(input_text)
        vector = vectorizer.transform([cleaned_text]).toarray()
        result = model.predict(vector)
        if result[0] == 1:
            st.error("Spam 🚨")
        else:
            st.success("Ham ✅")