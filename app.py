#!/usr/bin/python3
import requests
from bs4 import BeautifulSoup

def getData():
    url = "https://quotes.toscrape.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    print(f"Webpage Title: {soup.title.text}\n")

    quotes = soup.find_all("span", class_="text")

    return quotes


def printData(quotes):
    print("Quotes")
    for quote in quotes:
        print(f"- {quote.text}")

def main():
    quotes = getData()
    printData(quotes)

if __name__ == "__main__":
    main()