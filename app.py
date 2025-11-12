import streamlit as st
from inference import summarize_reviews

# --- Page config ---
st.set_page_config(page_title="Review Summarizer", page_icon="📝", layout="centered")

# --- Custom CSS for green background ---
st.markdown(
    """
    <style>
    /* Set solid green background */
    .stApp {
        background-color: #008000; /* solid green */
        color: white;
    }
    /* Style text area and widgets for readability */
    textarea, .stTextArea textarea {
        background-color: #f9fff9 !important;
        color: #000000 !important;
        border: 2px solid #006400;
        border-radius: 10px;
    }
    /* Radio buttons and labels */
    .stRadio label {
        color: #ffffff !important;
    }
    /* Buttons */
    div.stButton > button {
        background-color: #006400;
        color: white;
        border-radius: 8px;
        border: 1px solid white;
    }
    div.stButton > button:hover {
        background-color: #00a000;
        color: #ffffff;
    }
    /* Subheaders */
    h2, h3, .stSubheader {
        color: #ffffff !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- App UI ---
st.title("📝 Review Summarizer: Pros and Cons Generator")

text_input = st.text_area("Enter or paste product reviews below:")

summary_type = st.radio("Select summarization type:", ["Extractive", "Abstractive"])

if st.button("Summarize"):
    if text_input.strip():
        summary, sentiment = summarize_reviews(text_input, summary_type.lower())
        st.subheader("🟢 Summary (Pros & Cons):")
        st.write(summary)
        st.subheader("📊 Sentiment Analysis:")
        st.json(sentiment)
    else:
        st.warning("Please enter text to summarize.")
