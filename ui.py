import streamlit as st
import requests

st.title("🔥 FLAMES Calculator")

boy = st.text_input("Enter Boy Name")
girl = st.text_input("Enter Girl Name")

if st.button("Calculate"):
    if boy and girl:
        # Call abckend
        url = f"http://127.0.0.1:8000/flames?boy={boy}&girl={girl}"
        response = requests.get(url)

        if response.status_code == 200:
            result = response.json()["result"]
            st.success(result)
        else:
            st.error("Error from backend")
    else:
        st.warning("Please enter both names")





