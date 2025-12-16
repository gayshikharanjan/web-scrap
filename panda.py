import pandas as pd
df = pd.read_csv("books.csv", encoding="utf-8")
mapping = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
df["rating"] = df["rating"].map(mapping)
df.columns = df.columns.str.strip()
df['name'] = df['name'].str.strip()
df.drop_duplicates(inplace=True)
print(df.isnull().sum())
df.to_csv("books_cleaned.csv", index=False, encoding="utf-8")