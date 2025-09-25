import requests
from bs4 import BeautifulSoup

def fetch_headlines(url, output_file):
    try:
        # Step 1: Fetch HTML from the website
        print(f"🔎 Fetching news from {url} ...")
        response = requests.get(url)
        response.raise_for_status()  # check if request was successful

        # Step 2: Parse with BeautifulSoup
        soup = BeautifulSoup(response.text, "html.parser")

        # Step 3: Extract headlines (BBC uses <h2> tags)
        headlines = [h2.get_text(strip=True) for h2 in soup.find_all("h2")]

        # Step 4: Save to file
        with open(output_file, "w", encoding="utf-8") as f:
            for i, headline in enumerate(headlines, 1):
                f.write(f"{i}. {headline}\n")

        print(f"✅ {len(headlines)} headlines saved to {output_file}")

    except Exception as e:
        print("❌ Error:", e)

if __name__ == "__main__":
    url = "https://www.bbc.com/news"   # you can change to other sites
    output_file = "headlines.txt"
    fetch_headlines(url, output_file)
