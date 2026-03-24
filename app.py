import streamlit as st 
from textblob import TextBlob 
from utils.ai_utils import generate_response

st.title("Unified Customer Complaint Dashboard")

complaint = st.text_area("Enter Customer Complaint:")

if st.button("Analyze:"):
    if complaint:
        sentiment = TextBlob(complaint).sentiment.polarity

        if sentiment > 0:
            mood = "Positive"
        elif sentiment < 0:
            mood = "Negative"
        else:
            mood = "Neutral"
        st.write("### Sentiment:",mood)

        reply = generate_response(complaint)
        st.write("### Suggested Response:")
        st.write(reply)