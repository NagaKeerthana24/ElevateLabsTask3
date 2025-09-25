# 📰 News Headlines Web Scraper

## 📌 Objective

This project demonstrates how to **scrape top news headlines** from different news websites using **Python, requests, and BeautifulSoup**.
The scraper collects news headlines and saves them into a `.txt` file.

---

## 🚀 Features Implemented

### ✅ 1. Basic Version (Single Website Scraper)

* Scraped top headlines from **BBC News**.
* Used `requests` to fetch the webpage.
* Used `BeautifulSoup` to parse HTML and extract `<h2>` or headline tags.
* Saved the results into a text file named `headlines.txt`.

**Outcome:** First working version that automatically collects BBC headlines.

---

### ✅ 2. Extended Version (Multiple Website Scraper)

* Added support for **multiple websites**:

  * BBC News
  * CNN
  * The Hindu
* Scraped each site and saved all headlines into **`multiple_news_scraper.txt`**.

**Outcome:** Single script that scrapes from multiple sources at once.

---

### ✅ 3. User Input Version

* Added **interactive input**:

  * User selects the **website** (BBC, CNN, or The Hindu).
  * User specifies the **number of headlines** they want.
* Headlines are saved into **`user_input_news_scraper.txt`**.

**Outcome:** Flexible script where the user decides which site and how many headlines to fetch.

---

## ⚙️ Tools & Libraries

* **Python 3**
* **requests** → to fetch the webpage
* **BeautifulSoup (bs4)** → to parse HTML
* **os** → for file handling

Install dependencies (if not already installed):

```bash
pip install requests beautifulsoup4
```

---

## 📂 Project Files

* `news_scraper_basic.py` → Basic scraper (BBC only).
* `multiple_news_scraper.py` → Scraper for multiple news websites.
* `user_input_news_scraper.py` → Interactive user input version.
* `headlines.txt` → Output from basic scraper.
* `multiple_news_scraper.txt` → Output from multiple sites scraper.
* `user_input_news_scraper.txt` → Output from user input version.
* `README.md` → Project documentation.

---

✨ This project demonstrates a clear **step-by-step progression**:

* Start simple → Add multiple sources → Add user interaction.
