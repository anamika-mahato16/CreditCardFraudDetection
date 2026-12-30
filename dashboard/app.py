
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="FraudScope | Fraud Detection",
    page_icon="💳",
    layout="wide"
)


st.markdown(
    '''
    
<style>
.stApp {
    background: linear-gradient(135deg, #080D1F, #111936, #171239);
    color: #F8FAFC;
}

h1 {
    color: #FFFFFF !important;
    font-size: 42px !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #E0E7FF !important;
    font-weight: 700 !important;
}

p, label {
    color: #CBD5E1;
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #171B3A, #29245B, #3B1F61);
    border: 1px solid rgba(139, 92, 246, 0.55);
    padding: 25px 20px;
    border-radius: 20px;
    box-shadow: 0 8px 25px rgba(99, 102, 241, 0.15);
    transition: all 0.3s ease;
    min-height: 125px;
}

[data-testid="stMetric"]:hover {
    border-color: #22D3EE;
    box-shadow: 0 0 25px rgba(34, 211, 238, 0.25);
    transform: translateY(-3px);
}

[data-testid="stMetric"]:hover {
    border-color: #22D3EE;
    box-shadow: 0 0 22px rgba(34,211,238,0.25);
}

[data-testid="stMetricLabel"] {
    color: #C4B5FD !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

div[data-testid="stVerticalBlock"] > div:has(> div.stPlotlyChart) {
    background: linear-gradient(145deg, #111C32, #1E1B4B);
    border: 1px solid #4338CA;
    border-radius: 18px;
    padding: 16px;
    box-shadow: 0 0 15px rgba(99,102,241,0.12);
}

.stButton > button {
    background: linear-gradient(90deg, #6366F1, #A855F7, #EC4899);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 10px 24px;
    font-weight: 700;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    border: 1px solid #22D3EE;
    box-shadow: 0 0 18px rgba(34,211,238,0.4);
    color: white;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111936, #211449);
}

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}
</style>

    ''',
    unsafe_allow_html=True
)

st.markdown('''<style>
/* FRAUDSCOPE FINAL NEON UPGRADE */

/* FRAUDSCOPE FINAL NEON UPGRADE */

/* Main dashboard spacing */
.block-container {
    padding-top: 2rem !important;
    padding-bottom: 3rem !important;
    max-width: 1500px;
}

/* Section headings */
h2, h3 {
    color: #C4B5FD !important;
    font-weight: 750 !important;
    letter-spacing: 0.4px;
    margin-top: 25px !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #171B3A, #29245B, #3B1F61) !important;
    border: 1px solid rgba(139,92,246,0.55) !important;
    border-radius: 20px !important;
    padding: 24px 20px !important;
    box-shadow: 0 8px 25px rgba(99,102,241,0.15);
    transition: all 0.3s ease;
}

[data-testid="stMetric"]:hover {
    border-color: #22D3EE !important;
    box-shadow: 0 0 25px rgba(34,211,238,0.25);
    transform: translateY(-3px);
}

[data-testid="stMetricLabel"] {
    color: #C4B5FD !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-size: 27px !important;
    font-weight: 800 !important;
}

/* Chart containers */
[data-testid="stPlotlyChart"] {
    background: linear-gradient(145deg, #111936, #211747) !important;
    border: 1px solid rgba(139,92,246,0.4) !important;
    border-radius: 18px !important;
    padding: 12px !important;
    box-shadow: 0 5px 22px rgba(99,102,241,0.12);
}

/* Buttons */
.stButton > button {
    background: linear-gradient(100deg, #4F46E5, #9333EA, #C026D3) !important;
    color: white !important;
    border: 1px solid rgba(192,132,252,0.5) !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    padding: 10px 22px !important;
    transition: all 0.25s ease;
}

.stButton > button:hover {
    border-color: #22D3EE !important;
    box-shadow: 0 0 20px rgba(34,211,238,0.3);
}

/* Input fields */
.stNumberInput input,
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    background-color: #151B35 !important;
    color: #FFFFFF !important;
    border-color: #6366F1 !important;
    border-radius: 10px !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0D1530, #211449) !important;
    border-right: 1px solid rgba(139,92,246,0.25);
}

/* Dividers */
hr {
    border-color: rgba(139,92,246,0.3) !important;
}

/* Info messages */
[data-testid="stAlert"] {
    border-radius: 12px !important;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-thumb {
    background: linear-gradient(#6366F1, #A855F7);
    border-radius: 10px;
}

</style>''', unsafe_allow_html=True)


st.markdown('''
<style>
.stPlotlyChart {
    border-radius: 18px;
    overflow: hidden;
}

[data-testid="stPlotlyChart"] {
    background: linear-gradient(145deg, #111936, #211747);
    border: 1px solid rgba(139, 92, 246, 0.35);
    border-radius: 18px;
    padding: 12px;
    box-shadow: 0 5px 22px rgba(99, 102, 241, 0.12);
}

[data-testid="stPlotlyChart"]:hover {
    border-color: #22D3EE;
    box-shadow: 0 0 18px rgba(34, 211, 238, 0.18);
}
</style>
''', unsafe_allow_html=True)





st.markdown(
    """
<div style="padding:30px 32px; margin:12px 0 25px 0;
background:linear-gradient(120deg,#151B3D,#25205A,#321B50);
border:1px solid rgba(139,92,246,0.55);
border-radius:22px;
box-shadow:0 8px 30px rgba(99,102,241,0.16);">

<div style="display:flex; justify-content:space-between;
align-items:center; flex-wrap:wrap; gap:12px;">

<span style="color:#A5B4FC;font-size:12px;
font-weight:700;letter-spacing:3px;">
FINANCIAL DATA ANALYTICS
</span>

<span style="background:rgba(34,211,238,0.12);
color:#67E8F9;border:1px solid rgba(34,211,238,0.4);
padding:6px 13px;border-radius:20px;font-size:11px;">
● ML POWERED
</span>
</div>

<h1 style="margin:22px 0 5px 0;font-size:48px;
font-weight:850;color:#FFFFFF;">
FraudScope
</h1>

<p style="color:#E0E7FF;font-size:19px;font-weight:600;">
See the pattern. Detect the fraud.
</p>

<p style="color:#A5B4CC;font-size:14px;">
Intelligent transaction analysis and fraud prediction using Machine Learning.
</p>

<div style="height:3px;width:100%;margin-top:25px;
background:linear-gradient(90deg,#6366F1,#A855F7,#22D3EE,transparent);">
</div>
</div>
""",
    unsafe_allow_html=True
)




st.write(
    "An interactive dashboard for analysing "
    "credit card transactions and detecting potential fraud."
)




# Load Dataset
@st.cache_data
def load_data():
    data = pd.read_csv("dataset/creditcard.csv")
    return data

data = load_data()




# Transaction Overview
st.subheader("Transaction Overview")

total_transactions = len(data)
fraud_transactions = int(data['Class'].sum())
genuine_transactions = total_transactions - fraud_transactions

fraud_percentage = (fraud_transactions / total_transactions) * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Transactions", f"{total_transactions:,}")
col2.metric("Genuine Transactions", f"{genuine_transactions:,}")
col3.metric("Fraud Transactions", f"{fraud_transactions:,}")
col4.metric("Fraud Rate", f"{fraud_percentage:.3f}%")


# 1. TRANSACTION CLASS DISTRIBUTION

st.subheader("Transaction Class Distribution")

class_counts = data['Class'].value_counts()

st.write("Distribution of Genuine and Fraudulent Transactions")

fig = __import__('plotly.express').express.pie(
    names=['Genuine', 'Fraud'],
    values=[class_counts[0], class_counts[1]],
    title='Genuine vs Fraudulent Transactions',
    hole=0.55,
    color_discrete_sequence=['#22D3EE', '#F472B6']
)

fig.update_layout(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font_color='#E2E8F0',
    title_font_color='#A5B4FC'
)

st.plotly_chart(fig, use_container_width=True)


# 2. TRANSACTION AMOUNT ANALYSIS

st.subheader("Transaction Amount Analysis")

st.write("Comparing transaction amounts across genuine and fraudulent transactions.")

fig = __import__('plotly.express').express.box(
    data,
    x='Class',
    y='Amount',
    color='Class',
    title='Transaction Amount: Genuine vs Fraud',
    labels={
        'Class': 'Transaction Type',
        'Amount': 'Transaction Amount'
    },
    color_discrete_map={
        0: '#22D3EE',
        1: '#F472B6'
    }
)

fig.update_xaxes(
    tickvals=[0, 1],
    ticktext=['Genuine', 'Fraud'],
    gridcolor='#334155'
)

fig.update_yaxes(gridcolor='#334155')

fig.update_layout(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font_color='#E2E8F0',
    title_font_color='#A5B4FC'
)

st.plotly_chart(fig, use_container_width=True)


# 3. TRANSACTION TIME ANALYSIS

st.subheader("Transaction Time Analysis")

st.write("Analysing transaction activity over elapsed time.")

data['Elapsed Hour'] = (data['Time'] // 3600).astype(int)

time_data = data.groupby('Elapsed Hour').agg(
    Total_Transactions=('Class', 'count'),
    Fraud_Transactions=('Class', 'sum')
).reset_index()

fig = __import__('plotly.express').express.line(
    time_data,
    x='Elapsed Hour',
    y=['Total_Transactions', 'Fraud_Transactions'],
    title='Transaction Activity Over Elapsed Hours',
    labels={
        'value': 'Number of Transactions',
        'Elapsed Hour': 'Elapsed Hour',
        'variable': 'Transaction Type'
    },
    color_discrete_map={
        'Total_Transactions': '#818CF8',
        'Fraud_Transactions': '#F472B6'
    }
)

fig.update_layout(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font_color='#E2E8F0',
    title_font_color='#A5B4FC',
    xaxis=dict(gridcolor='#334155'),
    yaxis=dict(gridcolor='#334155')
)

st.plotly_chart(fig, use_container_width=True)
st.subheader("Fraud Detection Model Performance")
st.write("Performance metrics of the trained Logistic Regression model.")

model_package = __import__('joblib').load(
    "models/fraud_detection_model.pkl"
)
model = model_package['model']
scaler = model_package['scaler']
threshold = model_package['threshold']

col1, col2, col3 = st.columns(3)

col1.metric("Model Used", "Logistic Regression")
col2.metric("Decision Threshold", f"{threshold:.2f}")
col3.metric("Fraud Recall", "83.16%")

st.write(
    "The model uses Logistic Regression to classify "
    "transactions as genuine or potentially fraudulent."
)




st.subheader("Confusion Matrix")

st.write(
    "The confusion matrix evaluates how accurately "
    "the model identifies genuine and fraudulent transactions."
)

st.image(
    "visualizations/final_confusion_matrix.png",
    caption="Confusion Matrix - Logistic Regression Model",
    width=500
)

st.subheader("Transaction Prediction")

st.write(
    "Enter transaction details to check whether "
    "a transaction is potentially fraudulent."
)

st.info(
    "The prediction model uses the transaction features "
    "from the original dataset."
)

st.subheader("Select a Transaction")

st.write(
    "Choose a transaction from the dataset "
    "to check the model's prediction."
)

selected_index = st.number_input(
    "Transaction Number",
    min_value=0,
    max_value=len(data) - 1,
    value=0,
    step=1
)

if st.button("Predict Transaction"):

    selected_transaction = data.iloc[[int(selected_index)]].copy()

    selected_transaction["Hour"] = (
        selected_transaction["Time"] // 3600
    ) % 24

    actual_class = int(selected_transaction["Class"].iloc[0])

    transaction_features = selected_transaction.drop(
        columns=["Class"]
    )

    transaction_features = transaction_features[
        scaler.feature_names_in_
    ]

    scaled_transaction = scaler.transform(transaction_features)

    fraud_probability = model.predict_proba(
        scaled_transaction
    )[0][1]

    if fraud_probability >= threshold:
        st.error("Prediction: Potential Fraudulent Transaction")
    else:
        st.success("Prediction: Genuine Transaction")

    st.metric(
        "Fraud Probability",
        f"{fraud_probability * 100:.2f}%"
    )

    actual_label = "Fraudulent" if actual_class == 1 else "Genuine"

    st.write("Actual Dataset Result:", actual_label)

    if (fraud_probability >= threshold) == (actual_class == 1):
        st.success("Prediction matches the actual dataset result.")
    else:
        st.warning("Prediction differs from the actual dataset result.")



# Fraud Transaction Explorer

st.subheader("🚨 Fraud Transaction Explorer")

st.write(
    "Automatically identify all transactions predicted "
    "as potentially fraudulent by the model."
)

# Generate predictions for all transactions
if "fraud_probabilities" not in st.session_state:

    all_transactions = data.copy()

    if "Hour" not in all_transactions.columns:
        all_transactions["Hour"] = (
            all_transactions["Time"] // 3600
        ) % 24

    all_features = all_transactions.drop(
        columns=["Class"]
    )

    all_features = all_features[scaler.feature_names_in_]

    all_scaled = scaler.transform(all_features)

    st.session_state["fraud_probabilities"] = (
        model.predict_proba(all_scaled)[:, 1]
    )

# Get predicted fraud transactions
fraud_probabilities = st.session_state["fraud_probabilities"]

fraud_mask = fraud_probabilities >= threshold

fraud_transactions = pd.DataFrame({
    "Transaction Number": [
        f"TXN-{i+1:06d}" for i in range(len(data))
    ],
    "Amount": data["Amount"].values,
    "Fraud Probability": fraud_probabilities * 100
})

fraud_transactions = fraud_transactions[fraud_mask]

st.metric(
    "Predicted Fraud Transactions",
    len(fraud_transactions)
)

st.dataframe(
    fraud_transactions,
    use_container_width=True
)

# Download fraud transaction list
csv_data = fraud_transactions.to_csv(index=False)

st.download_button(
    label="Download Fraud Transactions CSV",
    data=csv_data,
    file_name="predicted_fraud_transactions.csv",
    mime="text/csv"
)

# Search Individual Transaction

st.subheader("🔎 Search Transaction")

st.write(
    "Enter a transaction reference number to check "
    "whether the model identifies it as potentially fraudulent."
)

transaction_id = st.text_input(
    "Enter Transaction Reference",
    placeholder="Example: TXN-000125"
)

if st.button("Search Transaction"):

    transaction_id = transaction_id.strip().upper()

    if (
        transaction_id.startswith("TXN-")
        and transaction_id[4:].isdigit()
    ):

        transaction_index = int(transaction_id[4:]) - 1

        if 0 <= transaction_index < len(data):

            probability = fraud_probabilities[transaction_index]

            transaction_amount = data.iloc[transaction_index]["Amount"]

            st.write("Transaction Reference:", transaction_id)

            st.metric(
                "Transaction Amount",
                f"{transaction_amount:.2f}"
            )

            st.metric(
                "Fraud Probability",
                f"{probability * 100:.2f}%"
            )

            if probability >= threshold:
                st.error("Prediction: Potential Fraudulent Transaction")
            else:
                st.success("Prediction: Genuine Transaction")

        else:
            st.warning("Transaction reference not found.")

    else:
        st.warning("Please enter a valid reference, e.g. TXN-000125.")


st.subheader("Project Summary")

st.write(
    """
    This dashboard provides an interactive analysis of credit card
    transactions and demonstrates fraud detection using Logistic Regression.

    It includes transaction distribution, amount analysis, time analysis,
    model performance evaluation, confusion matrix visualisation,
    and transaction-level prediction.

    The objective is to identify potentially fraudulent transactions
    while understanding the importance of precision, recall and
    class imbalance in fraud detection.
    """
)

st.info(
    "Note: This project is an educational demonstration using a "
    "historical anonymised dataset."
)
