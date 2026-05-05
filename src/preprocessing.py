# modules
import re
import string
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from nltk.corpus import stopwords
import nltk

# Download Stopwords (First time)
nltk.download('stopwords')

# Initialize
stop_words = set(stopwords.words('indonesian'))
factory = StemmerFactory()
stemmer = factory.create_stemmer()

def clean_text(text):
    """
    Clean text
    """
    # lowercase
    text = text.lower()

    # Remove the url
    text = re.sub(r"http\S+|www\S+", "", text)

    # Remove numbers
    text = re.sub(r"\d+", "", text)

    # Remove the marks
    text = text.translate(str.maketrans("", "", string.punctuation))

    return text

def preprocess_text(text):
    """
    Pipeline full preprocessing 
    """
    text = clean_text(text)

    words = text.split()

    # Remove Stopwords
    words = [word for word in words if word not in stop_words]

    # Stemming
    words = [stemmer.stem(word) for word in words]

    return " ".join(words)

