"""Beginner-friendly web scraper demo using Books to Scrape (a demo website)."""
from __future__ import annotations

import argparse
import csv
import sqlite3
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
DB_PATH = Path("scraper_data.db")
CSV_PATH = Path("scraped_books.csv")


def scrape_books(max_pages: int = 1) -> list[dict[str, str]]:
    """Collect book title, price, availability and product URL from demo pages."""
    results: list[dict[str, str]] = []
    page_url = BASE_URL
    headers = {"User-Agent": "StudentWebScraperDemo/1.0 (educational project)"}

    for page_number in range(max_pages):
        response = requests.get(page_url, headers=headers, timeout=20)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        for article in soup.select("article.product_pod"):
            title_tag = article.select_one("h3 a")
            price_tag = article.select_one(".price_color")
            stock_tag = article.select_one(".availability")
            if not title_tag or not price_tag or not stock_tag:
                continue
            results.append({
                "title": title_tag.get("title", "").strip(),
                "price": price_tag.get_text(strip=True),
                "availability": " ".join(stock_tag.get_text(" ", strip=True).split()),
                "product_url": urljoin(page_url, title_tag.get("href", "")),
                "scraped_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            })

        next_link = soup.select_one("li.next a")
        if not next_link or page_number == max_pages - 1:
            break
        page_url = urljoin(page_url, next_link.get("href", ""))
        time.sleep(1)  # Be polite to the demo website.

    return results


def save_to_sqlite(rows: list[dict[str, str]]) -> None:
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL, price TEXT, availability TEXT,
            product_url TEXT, scraped_at TEXT
        )""")
        connection.executemany(
            "INSERT INTO books (title, price, availability, product_url, scraped_at) VALUES (?, ?, ?, ?, ?)",
            [(r["title"], r["price"], r["availability"], r["product_url"], r["scraped_at"]) for r in rows],
        )


def export_to_csv() -> None:
    with sqlite3.connect(DB_PATH) as connection:
        rows = connection.execute(
            "SELECT title, price, availability, product_url, scraped_at FROM books ORDER BY id DESC"
        ).fetchall()
    with CSV_PATH.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["title", "price", "availability", "product_url", "scraped_at"])
        writer.writerows(rows)


def run_scraper(pages: int) -> None:
    print(f"Scraping up to {pages} page(s) from {BASE_URL} ...")
    books = scrape_books(pages)
    if not books:
        print("No books found. Please check the website or your internet connection.")
        return
    save_to_sqlite(books)
    export_to_csv()
    print(f"Saved {len(books)} book records to {DB_PATH} and exported {CSV_PATH}.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Scrape demo book listings and save them locally.")
    parser.add_argument("--pages", type=int, default=1, help="Number of listing pages to scrape (default: 1)")
    parser.add_argument("--schedule", action="store_true", help="Run automatically every 60 minutes")
    args = parser.parse_args()
    if args.pages < 1:
        parser.error("--pages must be at least 1")
    if not args.schedule:
        run_scraper(args.pages)
        return

    import schedule
    print("Scheduler started. Scraping every 60 minutes. Press Ctrl+C to stop.")
    run_scraper(args.pages)
    schedule.every(60).minutes.do(run_scraper, args.pages)
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nScheduler stopped.")


if __name__ == "__main__":
    main()
