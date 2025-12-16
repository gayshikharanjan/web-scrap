import requests
from bs4 import BeautifulSoup
import pandas as pd
import sqlite3
url="https://books.toscrape.com/"
response=requests.get(url)
print(response)
soup=BeautifulSoup(response.text,"html.parser")
Books=soup.select("article.product_pod")
data = []
for book in Books:
    name = book.select_one("h3 a")["title"]
    print(name)
    price = book.select_one("p.price_color").text
    print(price)
    rating_class = book.select_one("p.star-rating")["class"][1]
    print(rating_class)
    print("-----")
    data.append({
    "name": name,
    "price": price,
    "rating": rating_class
})
df=pd.DataFrame(data)
df=pd.DataFrame(data)
df.to_csv("books.csv", index=False,encoding="utf-8")
df.to_excel("books.xlsx", index=False)
conn=sqlite3.connect("books.db")
df.to_sql("books", conn, if_exists="replace", index=False)
conn.close()
