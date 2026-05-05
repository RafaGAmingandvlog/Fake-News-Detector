# modules
import pandas as pd

# Load data
df_real = pd.read_csv("data/real_news.csv")
df_hoax = pd.read_csv("data/hoax_news.csv")

# Validate column
required_columns = ["text", "label"]

for col in required_columns:
     if col not in df_real.columns:
        raise ValueError(f"Kolom '{col}' tidak ada di real_news.csv")
     if col not in df_hoax.columns:
        raise ValueError(f"Kolom '{col}' tidak ada di hoax_news.csv")
     
# Merge data
df = pd.concat([df_real, df_hoax])

# Cleaning
df = df.dropna()
df = df.drop_duplicates(subset=["text"])

# Shuffle data
df = df.sample(frac=1, random_state=42).reset_index(drop=True)


# =========================
# SAVE
# =========================
df.to_csv("data/final_dataset.csv", index=False)

print("✅ Dataset berhasil digabung!")
print("\n📊 Distribusi label:")
print(df["label"].value_counts())
