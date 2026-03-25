import streamlit as st
import requests

st.title("🔥 FLAMES Calculator")

boy = st.text_input("Enter Boy Name")
girl = st.text_input("Enter Girl Name")

if st.button("Calculate"):

    if not boy or not girl:
        st.warning("Please enter both names")

    else:
        url = "https://flames-project-6fiu.onrender.com/flames"

        params = {
            "boy": boy,
            "girl": girl
        }

        try:
            response = requests.get(url, params=params, timeout=10)

            if response.status_code == 200:
                data = response.json()
                result = data.get("result", "No result found")

                st.markdown(f"## 🔥 {result}")

            else:
                st.error(f"Backend error: {response.status_code}")

        except requests.exceptions.Timeout:
            st.error("⏳ Server is waking up... try again in a few seconds")

        except Exception as e:
            st.error(f"Error: {e}")