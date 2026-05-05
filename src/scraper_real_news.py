import feedparser
import pandas as pd
from newspaper import Article
import time

# RSS Feeds (Real News)
RSS_FEEDS = [
    "https://rss.kompas.com/kompas",
    "https://www.cnnindonesia.com/nasional/rss",
    "https://www.cnnindonesia.com/ekonomi/rss"
]

# Scrape article text
def get_article_text(url):
    try:
        article = Article(url)
        article.download()
        article.parse()
        return article.text
    
        if len(text) < 200:
            return None
        return text
    except Exception as e:
        print(f"Error Scraping: {e}")
        return None
    
# Main Scraper
def scrape_real_news(max_articles=50):
    data = []

    for feed_url in RSS_FEEDS:
        print(f"\n 📡 Fetching from: {feed_url}")

        feed = feedparser.parse(feed_url)

        for entry in feed.entries[:max_articles]:
            url = entry.link
            print(f"🔗 {url}")

            text = get_article_text(url)

            if text:
                data.append({
                    "text": text,
                    "label": 1
                })

            time.sleep(1) # Avoid blocking

    df = pd.DataFrame(data)
    print("\n✅ Total data:", len(df))
    return df

# Save to csv
def save_to_csv(df, filename="data/real_news.csv"):
    df.to_csv(filename, index=False)
    print(f"💾 Data saved to {filename}")

# Run script
if __name__ == "__main__":
    df = scrape_real_news(max_articles=20)
    save_to_csv(df)