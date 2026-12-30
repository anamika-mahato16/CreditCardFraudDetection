
# Credit Card Fraud Detection

## Project Overview
This project focuses on detecting potentially fraudulent credit card transactions using Machine Learning and Data Analytics.

The project analyses historical transaction data, explores patterns in genuine and fraudulent transactions, and builds a Logistic Regression classification model.

An interactive dashboard is developed using Streamlit to present the analysis and demonstrate model predictions.

## Objectives
- Analyse credit card transaction data.
- Understand patterns in fraudulent transactions.
- Perform Exploratory Data Analysis (EDA).
- Build a Machine Learning classification model.
- Evaluate model performance using suitable metrics.
- Develop an interactive Streamlit dashboard.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook

## Machine Learning Model
**Logistic Regression** is used for binary classification.

The model predicts whether a transaction is potentially fraudulent or genuine.

Class labels:
- 0 – Genuine transaction
- 1 – Fraudulent transaction

Class imbalance is addressed using class weighting.

## Model Performance

| Metric | Result |
|---|---:|
| Accuracy | 99.44% |
| Precision | 20.63% |
| Recall | 83.16% |
| F1-Score | 33.05% |

The classification threshold was selected using validation data.

## Interactive Dashboard
The Streamlit dashboard includes:
- Transaction overview
- Genuine vs fraudulent transaction distribution
- Transaction amount analysis
- Transaction time analysis
- Model performance
- Confusion matrix
- Dataset-based transaction prediction

## Project Structure

```text
CreditCardFraudDetection/
│
├── dataset/
├── notebooks/
│   └── Credit_Card_Fraud_Analysis.ipynb
│
├── visualizations/
├── models/
│   └── fraud_detection_model.pkl
│
├── dashboard/
│   └── app.py
│
├── README.md
└── .gitignore
