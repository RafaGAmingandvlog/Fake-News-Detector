# Modules
from src.preprocessing import preprocess_text
import joblib

def load_model():
    """
    Load model & vectorizer from models files
    """
    model = joblib.load("models/model.pkl")
    vectorizer = joblib.load("models/vectorizer.pkl")

    return model, vectorizer

def predict_text(text, model, vectorizer):
    """
    Predict the News (Real or Fake)
    """
    # Preprocess
    text = preprocess_text(text)

    text_tfidf = vectorizer.transform([text])

    prediction = model.predict(text_tfidf)[0]
    probability = model.predict_proba(text_tfidf)[0]
    confidence = max(probability)

    label = "REAL" if prediction == 1 else "HOAX"

    return label, confidence