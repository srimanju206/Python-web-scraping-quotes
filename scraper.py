import json
import time
from collections import Counter
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": "InternCircle-Learning-Project/1.0 (Educational scraper)"
}

def scrape_quotes():
    url = BASE_URL
    quotes = []

    while url:
        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            quote_elements = soup.select("div.quote")

            for item in quote_elements:
                text_element = item.select_one("span.text")
                author_element = item.select_one("small.author")

                if text_element is None or author_element is None:
                    continue

                quote_data = {
                    "text": text_element.get_text(strip=True),
                    "author": author_element.get_text(strip=True),
                    "tags": [
                        tag.get_text(strip=True)
                        for tag in item.select("a.tag")
                    ]
                }

                quotes.append(quote_data)

            next_page = soup.select_one("li.next a")

            if next_page:
                url = urljoin(BASE_URL, next_page["href"])
                time.sleep(1)
            else:
                url = None

        except requests.exceptions.RequestException as error:
            print("Request Error:", error)
            break

    return quotes


def save_data(quotes):

    # Save data as JSON
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(
            quotes,
            file,
            indent=2,
            ensure_ascii=False
        )

    # Save data as readable text
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for number, quote in enumerate(quotes, start=1):
            file.write(f"Quote {number}\n")
            file.write(f"Text: {quote['text']}\n")
            file.write(f"Author: {quote['author']}\n")
            file.write(f"Tags: {', '.join(quote['tags'])}\n")
            file.write("-" * 60 + "\n")


def display_summary(quotes):

    print("\n========== WEB SCRAPER RESULTS ==========")

    total_quotes = len(quotes)
    print("Total Quotes Scraped:", total_quotes)

    if total_quotes == 0:
        print("No quotes were collected.")
        return

    author_counts = Counter(
        quote["author"] for quote in quotes
    )

    tag_counts = Counter(
        tag
        for quote in quotes
        for tag in quote["tags"]
    )

    most_quoted_author = author_counts.most_common(1)[0]
    most_common_tag = tag_counts.most_common(1)

    print("Most Quoted Author:", most_quoted_author[0])
    print("Number of Quotes by Author:", most_quoted_author[1])

    if most_common_tag:
        print("Most Common Tag:", most_common_tag[0][0])
        print("Tag Frequency:", most_common_tag[0][1])
    else:
        print("Most Common Tag: None")

    print("\nFiles saved successfully:")
    print("1. quotes.json")
    print("2. quotes.txt")

    print("=========================================")


def main():

    print("Starting Web Scraper...")
    print("Fetching quotes from:", BASE_URL)

    quotes = scrape_quotes()

    if quotes:
        save_data(quotes)
        display_summary(quotes)
    else:
        print("No data collected. Please check your internet connection.")


if __name__ == "__main__":
    main()