# 📰 Fake News Detector (Python + NLP)

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Build](https://img.shields.io/badge/Build-Passing-brightgreen.svg)
![PRs](https://img.shields.io/badge/PRs-Welcome-orange.svg)

Aplikasi berbasis Python untuk mendeteksi apakah sebuah berita termasuk **REAL (asli)** atau **HOAX (palsu)** menggunakan teknik *Natural Language Processing (NLP)*.

---

## 🚀 Features

* 🔍 Deteksi berita HOAX vs REAL
* 🌐 Input teks manual
* 🧹 Preprocessing otomatis
* 🤖 Machine Learning (TF-IDF + Logistic Regression)
* 📊 Confidence score
* 🖥️ Web App (Streamlit)

---

## 🧠 Tech Stack

* Python
* pandas
* scikit-learn
* nltk
* Streamlit

---

## 📂 Project Structure

```
Fake-News-Detector/
│
├── src/
├── app/
├── data/
├── models/
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

```bash
git clone https://github.com/username/repo-name.git
cd repo-name
pip install -r requirements.txt
```

---

## ▶️ Usage

### CLI Mode

```bash
python main.py
```

### Web App

```bash
streamlit run app/app.py
```

---

## 📊 Dataset

Format:

```csv
text,label
"berita asli",1
"berita hoaks",0
```

---

## 📈 Model

* TF-IDF Vectorizer
* Logistic Regression

✔ Cepat
✔ Ringan
✔ Cocok untuk deployment awal

---

## ⚠️ Limitations

* Dataset terbatas
* Belum pakai deep learning
* Hanya analisis teks

---

## 🔮 Future Improvements

* IndoBERT / Transformer
* Multi-language
* Deployment cloud
* Model ensemble

---

## 📜 License

Project ini menggunakan **MIT License**.

Tambahkan file `LICENSE` di repo kamu dengan isi MIT License.

---

## 👨‍💻 Author
*Rafa Ramadhan*

---

## ⭐ Support

Jika project ini bermanfaat:

* ⭐ Star repo ini
* 🍴 Fork
* 🔧 Contribute

---
