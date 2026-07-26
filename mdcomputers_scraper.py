import requests
from bs4 import BeautifulSoup

search_term = "external harddrive"
url = f"https://mdcomputers.in/?route=product/search&search={search_term}"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

products = soup.find_all("div", class_="product-layout")

print("Products Found:\n")

for product in products:
    name = product.find("h4")
    price = product.find("p", class_="price")

    if name:
        print("Product:", name.text.strip())
    if price:
        print("Price:", price.text.strip())

    print("-" * 50)