
# Credit Card Fraud Detection

A Machine Learning and Data Analytics project to identify potentially fraudulent credit card transactions using Logistic Regression.

## Project Overview

This project analyses historical credit card transactions to understand patterns in genuine and fraudulent activities. It includes data cleaning, exploratory data analysis, model development, performance evaluation, and an interactive Streamlit dashboard.

## Objectives

- Analyse credit card transaction data.
- Perform Exploratory Data Analysis (EDA).
- Understand class imbalance.
- Build a Logistic Regression classification model.
- Evaluate the model using classification metrics.
- Develop an interactive Streamlit dashboard.

## Dataset

Source: Kaggle - Credit Card Fraud Detection

https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

The dataset contains anonymised transactions and 492 fraudulent transactions among 284,807 records.

Download `creditcard.csv` and place it inside the `dataset` folder.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook

## Machine Learning Model

**Logistic Regression (Binary Classification)**

- 0: Genuine transaction
- 1: Fraudulent transaction

Class imbalance is handled using class weighting. The classification threshold is selected using validation data.

## Model Performance

| Metric | Result |
|---|---:|
| Accuracy | 99.44% |
| Precision | 20.63% |
| Recall | 83.16% |
| F1-Score | 33.05% |

## Project Structure

```text
CreditCardFraudDetection/
├── dataset/
│   └── creditcard.csv
├── notebooks/
│   └── Credit_Card_Fraud_Analysis.ipynb
├── dashboard/
│   └── app.py
├── models/
│   └── fraud_detection_model.pkl
├── visualizations/
├── README.md
├── requirements.txt
└── .gitignore
