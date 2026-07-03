import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://books.toscrape.com/"

# Send a request to the website
response = requests.get(url)

# Parse the HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find all books
books = soup.find_all("article", class_="product_pod")

# Create an empty list
data = []

# Loop through each book
for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    availability = book.find("p", class_="instock availability").text.strip()

    data.append([title, price, availability])

# Convert data into a DataFrame
df = pd.DataFrame(data, columns=["Book", "Price", "Availability"])

# Print the data
print(df)

# Save the data as a CSV file
df.to_csv("books.csv", index=False)

print("\nData saved successfully as books.csv")