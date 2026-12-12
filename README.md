# 📩 SMS Spam Classifier

A Machine Learning web application built with **Python** and **Streamlit** that classifies SMS messages as **Spam** or **Not Spam (Ham)** in real time with confidence probabilities.

## 🚀 Features
- **Custom Naive Bayes Classifier:** Implemented Multinomial Naive Bayes from scratch with Laplace smoothing.
- **Text Preprocessing:** Lowercasing, URL normalization (`url_token`), and regex-based tokenization.
- **Interactive Web UI:** Built using Streamlit with one-click sample Spam and Normal messages for quick testing.
- **Confidence Scores:** Displays exact probability percentages for both Spam and Not Spam predictions.

## 📂 Project Structure
```text
sms-spam-classifier/
├── app.py              # Streamlit web application
├── train.py            # Text preprocessing, Naive Bayes training & prediction logic
├── make_csv.py         # Script to generate/format the SMS dataset
├── spam.csv            # Labeled SMS dataset (spam / ham)
├── spam_model.pkl      # Serialized trained model
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation