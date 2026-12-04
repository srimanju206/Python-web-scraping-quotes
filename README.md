Python Web Scraping – Quotes

Project Overview

This project is a simple Python web scraping application that extracts quotes, author names, and tags from the website "Quotes to Scrape" (https://quotes.toscrape.com/).

The project uses Requests to fetch webpage content and BeautifulSoup to parse HTML data.

Technologies Used

- Python
- Requests
- BeautifulSoup
- JSON
- HTML

Features

- Extracts quotes from the website.
- Collects author names.
- Extracts tags associated with quotes.
- Supports scraping multiple pages.
- Saves scraped data into JSON and TXT files.

Project Files

- "scraper.py" – Main Python scraping program.
- "quotes.json" – Stores scraped quote data in JSON format.
- "quotes.txt" – Stores scraped quote data in text format.

Installation

Install the required libraries:

pip install requests beautifulsoup4

How to Run

Run the following command:

python scraper.py

Output

The scraper successfully collected:

- 100 quotes
- 100 authors
- Tag frequency information

Generated output files:

- "quotes.json"
- "quotes.txt"

Website Used

https://quotes.toscrape.com/

Learning Outcome

This project helped me understand Python web scraping, HTTP requests, HTML parsing, data extraction, pagination, and saving extracted data into files.

Author

Manjusri R

Project Purpose

Developed as part of an online internship task for learning and practicing Python web scraping.