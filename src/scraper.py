from newspaper import Article

def get_text_from_url(url):
    """
    Fecthing news from url
    """
    try:
        article = Article(url)
        article.download()
        article.parse()

        text = article.text

        if not text:
            return None
        
        return text
    
    except Exception as e:
        print(f"Error Scraping: {e}")
        return None