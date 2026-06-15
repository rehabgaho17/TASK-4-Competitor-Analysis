import requests
from bs4 import BeautifulSoup

url = "https://internshala.com"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

print("REQUEST DONE")

print("STATUS CODE:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

print("TITLE:", soup.title.text.strip())