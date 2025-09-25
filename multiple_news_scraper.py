import requests
from bs4 import BeautifulSoup

# Headers to bypass scraping restrictions
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# Dictionary of news sites and their parsing rules
news_sites = {
    "BBC": {
        "url": "https://www.bbc.com/news",
        "tags": [("h2", None), ("h3", None)]   # BBC uses h2 and h3
    },
    "CNN": {
        "url": "https://edition.cnn.com/world",
        "tags": [("span", "container__headline-text")]
    },
    "The Hindu": {
        "url": "https://www.thehindu.com/news/",
        "tags": [("h3", "title")]
    }
}

# Function to scrape headlines
def scrape_headlines(site_name, config):
    try:
        response = requests.get(config["url"], headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        headlines = []

        for tag, cls in config["tags"]:
            elements = soup.find_all(tag, class_=cls) if cls else soup.find_all(tag)
            headlines.extend([h.get_text(strip=True) for h in elements])

        # Remove duplicates
        headlines = list(dict.fromkeys(headlines))
        return headlines
    except Exception as e:
        print(f"❌ Error scraping {site_name}: {e}")
        return []

# Main function
def main():
    filename = "multiple_news_scraper.txt"   # fixed filename

    with open(filename, "w", encoding="utf-8") as f:
        for site, config in news_sites.items():
            f.write(f"\n===== {site} Headlines =====\n")
            headlines = scrape_headlines(site, config)
            if headlines:
                for idx, headline in enumerate(headlines[:10], 1):  # top 10
                    f.write(f"{idx}. {headline}\n")
            else:
                f.write("No headlines found.\n")

    print(f"✅ Headlines saved to {filename}")

if __name__ == "__main__":
    main()
