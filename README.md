# AI Security Incident Text Classification

## Project Overview

This project focuses on classifying AI security incidents into different attack categories using Natural Language Processing (NLP) and Machine Learning techniques.

The model analyzes incident descriptions and predicts the most likely AI attack type.

## Dataset

Dataset:
AI Agent Security & Real-World Incidents (2024-2026)

Dataset Details:
- Original Records: 395
- Final Records Used: 331
- Original Classes: 55
- Final Classes: 15
- Missing Values: 0
- Duplicate Rows: 0

## Data Processing

The following preprocessing techniques were applied:

- Lowercase conversion
- URL removal
- Punctuation removal
- Stopword removal
- Lemmatization

TF-IDF was used for converting text data into numerical features.

## Machine Learning Models

Three classification models were evaluated:

1. Multinomial Naive Bayes
2. Logistic Regression
3. Linear Support Vector Machine (SVM)

## Model Performance

| Model | Accuracy |
|---|---|
| Multinomial Naive Bayes | 28.36% |
| Logistic Regression | 29.85% |
| Linear SVM | 52.24% |

Linear SVM achieved the highest accuracy and was selected as the final model.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- NLTK
- TF-IDF
- Streamlit

## How to Run

Install required libraries:
pip install -r requirements.txt

Run the application:

streamlit run app.py
