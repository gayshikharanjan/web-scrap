from bs4 import BeautifulSoup
import pandas as pd
import sqlite3
from urllib.parse import urljoin
import requests

# Load static HTML file instead of making a request
with open(r"C:\Users\user\OneDrive\Desktop\webscrap\venv\products.html", "r", encoding="utf-8") as f:
    html_content = f.read()

soup = BeautifulSoup(html_content, "html.parser")

titles = soup.select("h3")
print(f"Debug: Found {len(titles)} h3 titles")

items = soup.select("div.product-item")
if not items:
    print("Trying alternative selector...")
    items = soup.select(".row > div")

data = []
base_url = "https://web-scraping.dev/products"  # for joining relative image URLs

for p in items:
    name_tag = p.select_one("h3") or p.select_one("a")
    name = name_tag.get_text(strip=True) if name_tag else "N/A"

    price = "N/A"
    price_tag = p.select_one(".price") or p.select_one("span")
    if price_tag:
        price = price_tag.get_text(strip=True)

    img_tag = p.select_one("img")
    image_url = urljoin(base_url, img_tag["src"]) if img_tag else "N/A"

    if name != "N/A":
        data.append({
            "name": name,
            "price": price,
            "image_url": image_url
        })

if data:
    df = pd.DataFrame(data)
    print(df)
    df.to_csv("products_output.csv", index=False)

    conn = sqlite3.connect("products.db")
    df.to_sql("products_table", conn, if_exists="replace", index=False)
    conn.close()
else:
    print("Still 0 items. Check your static HTML file selectors.")