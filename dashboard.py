import streamlit as st
import requests

st.set_page_config(page_title="Recommendation System", layout="centered")

st.title("🛒 Product Recommendation System")

st.write("Enter a user ID to get personalized product recommendations.")

user_id = st.number_input("Enter User ID", min_value=1, step=1)

if st.button("Get Recommendations"):
    try:
        response = requests.post(
            "http://127.0.0.1:5000/recommend",
            json={"user_id": int(user_id)}
        )

        data = response.json()

        # Handle different responses
        if "error" in data:
            st.error(data["error"])

        elif "message" in data:
            st.warning(data["message"])

        else:
            st.success("Recommended Products:")
            for item in data["recommendations"]:
                st.write(f"👉 {item}")

    except requests.exceptions.ConnectionError:
        st.error("🚨 Flask API is not running! Please start app.py first.")