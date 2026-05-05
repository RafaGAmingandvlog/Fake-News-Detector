# Modules
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from src.preprocessing import preprocess_text
import joblib

def train_model(df):
    """
    Train model fake news detector
    """
    # Split the feature & label
    X = df["text"].apply(preprocess_text)
    y = df["label"]

    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # TF-IDF Vectorizer
    vectorizer = TfidfVectorizer()

    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)

    # Model
    model = LogisticRegression()
    model.fit(X_train_tfidf, y_train)

    # Evaluation
    y_pred = model.predict(X_test_tfidf)

    print("\n===EVALUATION===")
    print(classification_report(y_test, y_pred, zero_division=0))

    return model, vectorizer

def save_model(model, vectorizer):
    """
    Save model & vectorizer
    """
    joblib.dump(model, "models/model.pkl")
    joblib.dump(vectorizer, "models/vectorizer.pkl")

    print("\nModel save succesfully!")