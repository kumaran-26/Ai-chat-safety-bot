import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict/"

st.title(" AI Safety Chat")

age = st.number_input("Enter your age", min_value=5, max_value=100, step=1)
message = st.text_area("Enter your message")

if st.button("Check Safety"):
    if not message.strip():
        st.warning("Please type a message first.")
    else:
        payload = {"user_age": age, "message": message}
        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            result = response.json()
            st.subheader("🔍 AI Safety Output")
            st.write(f"**Abuse Detected:** {result['abuse_detected']} (Score: {result['abuse_score']})")
            st.write(f"**Escalation Detected:** {result['escalation_detected']}")
            st.write(f"**Crisis Detected:** {result['crisis_detected']}")
            st.write(f"**Blocked by Age Filter:** {result['blocked_by_age_filter']}")
        else:
            st.error("❌ API call failed. Make sure FastAPI is running.")
