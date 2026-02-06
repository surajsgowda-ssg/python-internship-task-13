# Task 13: Web Scraping Using BeautifulSoup

import requests
from bs4 import BeautifulSoup
import csv

URL = "https://books.toscrape.com/"

print("=== Web Scraping Demo ===")

try:
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    extracted_data = []

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        availability = book.find("p", class_="instock availability").text.strip()

        extracted_data.append([title, price, availability])

    # Save to CSV
    with open("books.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Price", "Availability"])
        writer.writerows(extracted_data)

    print("Data scraped successfully!")
    print("Saved to books.csv")

except Exception as e:
    print("Error during scraping:", e)

print("\nTask 13 completed successfully.")
