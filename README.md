📩 SMS Spam Detection using NLP

This project implements SMS spam detection using multiple Natural Language Processing techniques and machine learning models.

Features:

Bag of Words + Naive Bayes → 98% accuracy
TF-IDF + Naive Bayes → 98% accuracy
Word2Vec + Logistic Regression → 85% accuracy

Techniques Used:

Text preprocessing: lowercasing, removing special characters, lemmatization
Feature extraction: Bag of Words, TF-IDF, Word2Vec, Avg Word2Vec
Model training and evaluation with scikit-learn
Deployment using Streamlit for real-time SMS prediction

Observations:

Short messages are highly keyword-driven → frequency-based methods perform best
Word embeddings (Word2Vec) capture semantics but perform slightly lower on small SMS datasets
Demonstrates end-to-end NLP pipeline from preprocessing to deployment

Usage :

Clone the repository
Train or load the saved model (pickle)
Run the Streamlit app:
streamlit run app/streamlit_tfidf.py
Enter a message to predict Spam (🚨) or Ham (✅)