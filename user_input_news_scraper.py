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
        "tags": [("h2", None), ("h3", None)]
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
def scrape_headlines(site_name, config, limit):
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
        return headlines[:limit]  # return only required number
    except Exception as e:
        print(f"❌ Error scraping {site_name}: {e}")
        return []

# Main function
def main():
    print("Available news sites:", ", ".join(news_sites.keys()))
    site_choice = input("Enter the news site you want to scrape: ").strip()

    if site_choice not in news_sites:
        print("❌ Invalid choice. Please enter one of:", ", ".join(news_sites.keys()))
        return

    try:
        limit = int(input("How many headlines do you want? "))
        if limit <= 0:
            raise ValueError
    except ValueError:
        print("❌ Please enter a valid positive number for headlines.")
        return

    filename = "user_input_news_scraper.txt"  # fixed filename

    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"\n===== {site_choice} Headlines =====\n")
        headlines = scrape_headlines(site_choice, news_sites[site_choice], limit)
        if headlines:
            for idx, headline in enumerate(headlines, 1):
                f.write(f"{idx}. {headline}\n")
        else:
            f.write("No headlines found.\n")

    print(f"✅ Headlines from {site_choice} saved to {filename}")

if __name__ == "__main__":
    main()
