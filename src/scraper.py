import requests
from bs4 import BeautifulSoup

def fetch_page(url):
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    return r.text

def parse_price(html, selector):
    soup = BeautifulSoup(html, "html.parser")
    el = soup.select_one(selector)
    return el.get_text(strip=True) if el else None
