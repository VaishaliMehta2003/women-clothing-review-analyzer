# 🛍️ Women Clothing Review Analyzer

An end-to-end Data Science project that analyzes customer reviews from a women’s clothing e-commerce platform to extract insights, predict recommendations, and estimate ratings.

---

## 🚀 Live Demo
(https://women-clothing-review-analyzer.streamlit.app/)

---

## 📌 Problem Statement

The goal is to analyze customer behavior using:
- Customer demographics
- Product reviews

And to:
- Understand customer sentiment
- Identify key issues
- Predict recommendations
- Predict ratings from reviews

---

## 🎯 Objectives

- Perform Exploratory Data Analysis (EDA)
- Perform Sentiment Analysis
- Identify drivers of recommendation
- Perform Topic Modeling (LDA)
- Build Machine Learning models
- Deploy a web application

---

## 📊 Features

- Sentiment Analysis (Positive / Negative)
- Recommendation Prediction (Yes / No)
- Rating Prediction (1–5)
- Topic Modeling
- Word Cloud Visualization
- Interactive Web App (Streamlit)

---

## 🧠 Tech Stack

- Python
- Pandas, NumPy
- Matplotlib, Seaborn
- Scikit-learn
- NLP (TF-IDF, LDA)
- Streamlit

---

## 📂 Project Files

- app.py
- recommend_model.pkl
- rating_model.pkl
- tfidf.pkl
- requirements.txt
- notebook.ipynb

---

## ⚙️ Models Used

1. Recommendation Model
   - Algorithm: Logistic Regression
   - Input: Review text + Age + Rating
   - Output: Recommend (Yes/No)

2. Rating Prediction Model
   - Algorithm: Linear Regression
   - Input: Review text
   - Output: Predicted rating

---

## 🔍 Key Insights

- Size and fit issues are the main reason for negative reviews
- Words like "disappointed" and "returned" indicate dissatisfaction
- Positive reviews focus on comfort, style, and quality
- Product-related issues matter more than location or age

---

## 📈 Model Performance

Recommendation Model:
- Accuracy: ~95%

Rating Prediction Model:
- RMSE: ~0.87
- R² Score: ~0.36

---

## 💻 How to Run

1. Install requirements:
   pip install -r requirements.txt

2. Run app:
   https://women-clothing-review-analyzer.streamlit.app/

---

## 🌐 Deployment

Deployed using Streamlit Cloud

---

## 👩‍💻 Author

Vaishali  
Aspiring Data Analyst / Data Scientist
