import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "http://books.toscrape.com/catalogue/page-{}.html"

all_books = []

# Scrape multiple pages (1–5)
for page in range(1, 6):
    url = BASE_URL.format(page)
    response = requests.get(url)

    if response.status_code != 200:
        print(f"Failed to fetch page {page}")
        continue

    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    for book in books:
        # Name
        name = book.h3.a["title"]

        # Price
        price = book.find("p", class_="price_color").text.strip()

        # Rating
        rating_class = book.find("p", class_="star-rating")["class"]
        rating = rating_class[1]
        
        print(f"Name: {name} | Price: {price} | Rating: {rating}")

        all_books.append({
            "Name": name,
            "Price": price,
            "Rating": rating
        })

# Convert to DataFrame
df = pd.DataFrame(all_books)

# Save to CSV
df.to_csv("books_data.csv", index=False, encoding="utf-8")

print("✅ Scraping completed! Data saved in books_data.csv")