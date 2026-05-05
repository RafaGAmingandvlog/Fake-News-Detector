# Modules
import time
import pandas as pd
from src.model import train_model, save_model
from src.predict import load_model, predict_text
from src.scraper import get_text_from_url


def main():
    print('Fake News Detector - Stage 7')

    # Load Dataset
    print("Loading Dataset...")

    df = pd.read_csv("data/final_dataset.csv")

    print("\n📊Label distribution:")
    print(df["label"].value_counts())

    # Train model
    print("\n🤖Training model...")
    model, vectorizer = train_model(df)

    # Save model
    save_model(model, vectorizer)

    # Load Model (inference)
    model, vectorizer = load_model()

    print("\n🧪 Testing model (Inference Mode)\n")

    # Prediction Loop
    while True:
        user_input = input("Enter the news text or URL (or type 'exit'): ")
        
        if user_input.lower() == "exit":
            print("👋Logging off...")
            break

        # Checking Url
        if user_input.startswith("http"):
            print("🌐 Fecthing news from URL...")
            text = get_text_from_url(user_input)
            
            if text is None:
                print("❌Failed to fetch news from URL. Please try again.")
                continue

            print("\n📰 News preview:")
            print(text[:300], "...\n") # Shows half the news
        
        else:
            text = user_input

        # Prediction
        label, confidence = predict_text(text, model, vectorizer)

        print(f"\n🧾 Result: {label}")
        print(f"📊 Confidence: {confidence:.2f}\n")

if __name__ == "__main__": 
    main()
