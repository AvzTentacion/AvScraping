import requests
from bs4 import BeautifulSoup

# 1. Download the webpage HTML
url = "https://toscrape.com"
response = requests.get(url)

# 2. Feed the HTML code into Beautiful Soup
soup = BeautifulSoup(response.text, "html.parser")

# 3. Print the webpage title text
print(f"Webpage Title: {soup.title.text}\n")

# 4. Find all quote text elements on the page (they use the 'text' class)
quotes = soup.find_all("span", class_="text")

print("--- Top Quotes ---")
for quote in quotes:
    print(f"- {quote.text}")