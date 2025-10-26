import pandas as pd
import pickle
import streamlit as st
import plotly.express as px  # type: ignore

# Load the model and scaler
model = pickle.load(open('C:/ruchita/interpreter/model_churn.pkl', 'rb'))
scaler = pickle.load(open('C:/ruchita/interpreter/scaler_churn.pkl', 'rb'))

# Custom CSS with Black Background and Contrast Enhancements
st.markdown("""
    <style>
    /* Full Page Background Color */
    .reportview-container {
        background-color: black;
        color: white;
    }

    /* Title Styling */
    h1 {
        font-size: 36px;
        color: #FF5733; /* Bright color for contrast */
        font-family: 'Arial', sans-serif;
    }

    /* Sidebar Styling */
    .sidebar .sidebar-content {
        background-color: #333333; /* Dark gray for sidebar */
        color: white;
        border-radius: 10px;
        padding: 20px;
    }

    /* Custom button styles */
    .stButton > button {
        background-color: #4CAF50; /* Green */
        color: white;
        font-size: 18px;
        padding: 12px 20px;
        border-radius: 8px;
        border: none;
        transition: background-color 0.3s ease, transform 0.3s ease;
    }

    .stButton > button:hover {
        background-color: #45a049; /* Darker Green */
        transform: scale(1.05);
    }

    /* Make headers more prominent */
    .css-1v3fvcr {
        color: #FF5733; /* Bright Orange */
        font-size: 22px;
        font-weight: bold;
        font-family: 'Verdana', sans-serif;
    }

    /* Adjust slider and selectbox styles */
    .stSlider, .stSelectbox, .stRadio, .stTextInput {
        background-color: #444444; /* Light gray background for inputs */
        color: white;
        border: 2px solid #00FFFF; /* Light cyan border color */
        border-radius: 5px;
        padding: 10px;
        font-size: 16px;
    }

    /* Card-like appearance for input fields */
    .stRadio, .stSelectbox, .stSlider {
        box-shadow: 0 2px 5px rgba(0, 0, 0, 0.2);
    }

    /* Prediction result text styling */
    .prediction-result {
        font-size: 20px;
        font-weight: bold;
        font-family: 'Arial', sans-serif;
        padding: 20px;
        text-align: center;
        border-radius: 8px;
        margin-top: 30px;
    }

    /* Green color for positive predictions */
    .prediction-positive {
        background-color: #28a745;
        color: white;
    }

    /* Red color for negative predictions */
    .prediction-negative {
        background-color: #dc3545;
        color: white;
    }

    /* Customize bar chart appearance */
    .plotly-graph-div {
        background-color: #333333; /* Dark background for chart */
        color: white;
        border-radius: 8px;
        padding: 20px;
    }

    /* Responsive Design */
    @media (max-width: 768px) {
        .reportview-container {
            background-color: black;
            color: white;
        }
        h1 {
            font-size: 30px;
        }
        .stButton > button {
            font-size: 16px;
            padding: 10px 15px;
        }
    }
    </style>
""", unsafe_allow_html=True)

st.title('Churn Customer Prediction')

# User input fields
gender = st.selectbox("Gender", ['Male', 'Female'])
scitizen = st.radio('Senior Citizen', ('Yes', 'No'))
partner = st.radio('Partner', ('Yes', 'No'))
dependents = st.radio('Dependents', ('No', 'Yes'))
tenure = st.slider("Tenure", 0, 80, help="Number of months the customer has been with the company.")
pservice = st.radio('Phone Service', ('No', 'Yes'))
multiline = st.radio('Multilines', (0, 1, 2))
internetservices = st.radio('Internet Services', ('DSL', 'Fiber optic', 'No'))
onlinesecurity = st.selectbox('Online Security', ('No', 'Yes', 'No internet service'))
onlinebackup = st.radio('Online Backup', ('Yes', 'No', 'No internet service'))
device_protect = st.radio('Device Protection', ('No', 'Yes', 'No internet service'))
techsupp = st.radio('Tech Support', ('No', 'Yes', 'No internet service'))
streamtv = st.radio('Stream TV', ('No', 'Yes', 'No internet service'))
streamov = st.radio('Stream Movies', ('No', 'Yes', 'No internet service'))
contract = st.selectbox('Contract', ['Month-to-month', 'One year', 'Two year'])
paperless = st.radio('Paperless Billing', ('Yes', 'No'))
payment = st.selectbox('Payment Method', ['Electronic check', 'Mailed check', 'Bank transfer (automatic)', 'Credit card (automatic)'])
monthly_charges = st.slider('Monthly Charges', 0.0, 120.0, step=0.1)  # Allow float values for monthly charges
total_charges = st.slider('Total Charges', 0.0, 9000.0, step=0.1)  # Allow float values for total charges

# Transforming inputs into numeric values
gender = 0 if gender == 'Male' else 1
senior_citizen = 1 if scitizen == 'Yes' else 0
partner = 1 if partner == 'Yes' else 0
dependents = 1 if dependents == 'Yes' else 0
phone_service = 1 if pservice == 'Yes' else 0
multiline = multiline  # Already numeric (0, 1, 2)
internet_services = {'DSL': 0, 'Fiber optic': 1, 'No': 2}[internetservices]
onlinesecurity = {'Yes': 1, 'No': 0, 'No internet service': 2}[onlinesecurity]
onlinebackup = {'Yes': 1, 'No': 0, 'No internet service': 2}[onlinebackup]
device_protect = {'Yes': 1, 'No': 0, 'No internet service': 2}[device_protect]
techsupp = {'Yes': 1, 'No': 0, 'No internet service': 2}[techsupp]
streamtv = {'Yes': 1, 'No': 0, 'No internet service': 2}[streamtv]
streamov = {'Yes': 1, 'No': 0, 'No internet service': 2}[streamov]
contract = {'Month-to-month': 0, 'One year': 1, 'Two year': 2}[contract]
paperlessbilling = 1 if paperless == 'Yes' else 0
paymentmethod = {'Electronic check': 0, 'Mailed check': 1, 'Bank transfer (automatic)': 2, 'Credit card (automatic)': 3}[payment]

# Prepare the input features as a DataFrame

if st.button('Predict'):
    with st.spinner('Making prediction...'):

        pred_data = pd.DataFrame([[gender, senior_citizen, partner, tenure, dependents, phone_service, multiline, internet_services,
                                onlinesecurity, onlinebackup, device_protect, techsupp, streamtv, streamov, contract, paperlessbilling,
                                paymentmethod, monthly_charges, total_charges]], 
                                columns=["gender", "SeniorCitizen", "Partner", "Dependents", "tenure", "PhoneService", "MultipleLines", 
                                        "InternetService", "OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport", 
                                        "StreamingTV", "StreamingMovies", "Contract", "PaperlessBilling", "PaymentMethod", 
                                        "MonthlyCharges", "TotalCharges"])

        # Scaling the input
        pred_data = scaler.transform(pred_data)

        # Making the prediction
        prediction = model.predict(pred_data)

        # Prediction Result with Emojis
        if prediction == 1:
            st.markdown('<div class="prediction-result prediction-negative">🚨 The Customer is likely to churn 🚨</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="prediction-result prediction-positive">👍 The Customer is likely to stay 👍</div>', unsafe_allow_html=True)

        # Prediction Probability Visualization
        prediction_prob = model.predict_proba(pred_data)[0][1]  # Probability of churn
        fig = px.bar(x=['Likely to Churn', 'Likely to Stay'], y=[prediction_prob, 1-prediction_prob], labels={'x':'Prediction', 'y':'Probability'})
        st.plotly_chart(fig)

# Clear button to reset inputs
if st.button('Rerun'):
    st.rerun()
