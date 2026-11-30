# Automated Web Scraper with Scheduler

A beginner-friendly Python project that collects book listings from **Books to Scrape**, a website made for scraping practice. It stores records in SQLite and exports them to CSV. It can also repeat automatically every 60 minutes.

## Features
- Extracts book title, price, availability and product URL
- Saves records in a local SQLite database (`scraper_data.db`)
- Exports collected records to `scraped_books.csv`
- Supports a one-time run or an automatic 60-minute schedule
- Includes a page limit and a one-second pause between pages

## Requirements
- Python 3.9 or newer
- Internet connection

## Setup
Open a terminal in this project folder and run:

```bash
python -m venv venv
```

Activate the environment:

**Windows**
```bash
venv\Scripts\activate
```

**macOS/Linux**
```bash
source venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## Run the project
Scrape the first page:
```bash
python scraper.py
```

Scrape up to five pages:
```bash
python scraper.py --pages 5
```

Run once immediately and then repeat every 60 minutes:
```bash
python scraper.py --schedule
```

Press `Ctrl+C` to stop the scheduler.

## Output files
- `scraper_data.db` — SQLite database containing scraped records
- `scraped_books.csv` — spreadsheet-friendly CSV export

These files are generated after the first successful run and are intentionally excluded from Git using `.gitignore`.

## Project workflow
1. `requests` downloads the demo webpage.
2. `BeautifulSoup` parses the HTML and finds book listing elements.
3. Python extracts each book's title, price, availability and product URL.
4. `sqlite3` stores the records in a database.
5. `csv` exports the stored records.
6. `schedule` repeats the scraper every 60 minutes when scheduler mode is enabled.

## Technologies
Python, Requests, BeautifulSoup, SQLite, CSV, Schedule.

## Educational use and responsible scraping
This project targets Books to Scrape, a demo website intended for scraping practice. For other websites, check their terms, robots.txt, access rules and applicable laws before collecting data. Do not bypass logins, CAPTCHAs, paywalls or access controls, and avoid sending frequent requests.

## Author
Add your name and college details here before submitting or publishing.
