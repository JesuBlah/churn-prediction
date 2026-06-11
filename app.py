import streamlit as st
from predict import predict

st.title(
"Customer Churn Predictor"
)

age = st.number_input(
"Age"
)

spend = st.number_input(
"Monthly Spend"
)

calls = st.number_input(
"Support Calls"
)

months = st.number_input(
"Contract Months"
)

if st.button(
"Predict"
):

    result = predict(
        age,
        spend,
        calls,
        months
    )

    st.success(
        result
    )