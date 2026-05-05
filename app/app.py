# Modules
import streamlit as st
from src.predict import predict_text, load_model
from src.scraper import get_text_from_url

# Load model
model, vectorizer = load_model()

st.set_page_config(page_title="Fake News Detector", layout="centered")
st.title("📰 Fake News Detector")
st.write("A news detector that can distinguish between real and fake news.")

# Input session
if "text" not in st.session_state:
    st.session_state["text"] = ""


# Input mode
mode = st.radio("Choose the input mode:", ["Text", "URL"])

# Input Text
if mode == "Text":
    text_input = st.text_area("Enter the news text")

    st.session_state["text"] = text_input

# Input URL
elif mode == "URL":
    url = st.text_input("Enter the news URL")

    if st.button("Fetch news"):
        if not url.strip():
            st.warning("Please enter the news URL.")
        else:
            with st.spinner("Scraping news..."):
                fetched_text = get_text_from_url(url)

            if fetched_text:
                st.session_state["text"] = fetched_text
                st.success("News fetched successfully!")
                st.text_area("Preview", fetched_text[:500], height=200)
            else:
                st.error("Failed to fetch news. Please check the URL.")

# Final text
text = st.session_state.get("text", "").strip()

# Info text
if len(text) > 0:
    st.info(f"Length text: {len(text)} characters")

# Disable button (if empty)
is_disabled = len(text) == 0

# Prediction
if st.button("Prediction"):

    #if not text:
        #st.warning("Please enter the news text or URL.")
    #else:
        with st.spinner("Analyzing..."):
            label, confidence = predict_text(text, model, vectorizer)

            # Output
            if label == "REAL":
                st.success(f"Prediction: {label}")
            else:
                st.error(f"Prediction: {label}")

            st.write(f"Confidence: {confidence:.2f}")

        