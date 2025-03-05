# install dependencies: pip install requests beautifulsoup4 pandas openpyxl
import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_olx(query):
    url = f"https://www.olx.pl/oferty/q-{query}/"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    
    listings = []
    for item in soup.find_all("div", class_="offer-wrapper"):
        title = item.find("a", class_="link").text.strip()
        price = item.find("p", class_="price").text.strip()
        link = item.find("a", class_="link")["href"]
        listings.append([title, price, link])
    
    df = pd.DataFrame(listings, columns=["Title", "Price", "Link"])
    df.to_excel("olx_data.xlsx", index=False)
    print("Dane zapisane do olx_data.xlsx")

scrape_olx("laptop")