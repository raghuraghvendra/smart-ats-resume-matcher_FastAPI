import streamlit as st
import requests

st.title("AI Business Intelligence Assistant")

deal = st.text_area("Enter Business Deal")

if st.button("Analyze"):

    response = requests.post(
        "http://127.0.0.1:8000/analyze",
        json={
            "deal": deal
        }
    )

    result = response.json()

    st.subheader("Current Deal")
    st.write(result["current_deal"])

    st.subheader("Similar Deals")
    st.write(result["similar_deals"])

    st.subheader("AI Analysis")
    st.write(result["analysis"])