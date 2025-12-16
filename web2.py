import requests
from bs4 import BeautifulSoup
import pandas as pd
import sqlite3

url = "https://books.toscrape.com/"
response = requests.get(url)
response.encoding = "utf-8"
soup = BeautifulSoup(response.text, "html.parser")
soup2 = soup.find_all('article', class_="product_pod")

data = []  # Define data list before the loop

for book in soup2:
    name = book.find("h3").a["title"]
    print(name)
    price = book.find('div', class_="product_price").find('p', class_='price_color').text
    print(price)
    rating_class = book.find('p', class_="star-rating")
    rating_text = rating_class["class"][1]
    print(rating_text)
    print("-----")
    data.append({
        "name": name,
        "price": price,
        "rating": rating_text
    })

df = pd.DataFrame(data)
df.to_csv("books.csv", index=False, encoding="utf-8")
df.to_excel("books.xlsx", index=False)
conn = sqlite3.connect("books.db")
df.to_sql("books", conn, if_exists="replace", index=False)
conn.close()