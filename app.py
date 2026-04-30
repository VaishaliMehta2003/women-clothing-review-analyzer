import streamlit as st
import pickle
import numpy as np
import re
from scipy.sparse import hstack

# -----------------------------
# Load models (IMPORTANT: names must match files)
# -----------------------------
recommend_model = pickle.load(open("recommend_model.pkl", "rb"))
tfidf = pickle.load(open("tfidf.pkl", "rb"))
rating_model = pickle.load(open("rating_model.pkl", "rb"))

# -----------------------------
# App UI
# -----------------------------
st.set_page_config(page_title="Review Analyzer", layout="centered")

st.title("🛍️ Women Clothing Review Analyzer")
st.write("Analyze customer reviews and predict sentiment, recommendation, and rating.")

# -----------------------------
# User Inputs
# -----------------------------
age = st.number_input("Enter Customer Age", min_value=10, max_value=100, value=25)
rating_input = st.slider("Given Rating (used for sentiment)", 1, 5, 3)
review = st.text_area("Enter Review Text")

# -----------------------------
# Prediction Button
# -----------------------------
if st.button("Analyze Review"):

    if review.strip() == "":
        st.warning("⚠️ Please enter a review first!")
    else:
        # -----------------------------
        # Step 1: Clean text
        # -----------------------------
        review_clean = re.sub(r'[^a-z\s]', '', review.lower())

        # -----------------------------
        # Step 2: Convert to TF-IDF
        # -----------------------------
        review_vec = tfidf.transform([review_clean])

        # -----------------------------
        # Step 3: Sentiment (simple rule)
        # -----------------------------
        sentiment = "Positive 😊" if rating_input >= 4 else "Negative 😞"

        # -----------------------------
        # Step 4: Recommendation Prediction
        # (5000 TF-IDF + 2 numerical = 5002)
        # -----------------------------
        num_features = np.array([[age, rating_input]])
        final_input = hstack([review_vec, num_features])

        rec_pred = recommend_model.predict(final_input)[0]

        # -----------------------------
        # Step 5: Rating Prediction
        # (ONLY TF-IDF → 5000 features)
        # -----------------------------
        rating_pred = rating_model.predict(review_vec)[0]

        # -----------------------------
        # Step 6: Display Results
        # -----------------------------
        st.subheader("🔍 Results")

        st.write("**Sentiment:**", sentiment)

        if rec_pred == 1:
            st.success("👍 Customer WILL RECOMMEND this product")
        else:
            st.error("👎 Customer will NOT recommend this product")

        st.write("**Predicted Rating:**", round(rating_pred, 2))