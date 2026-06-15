import requests
from bs4 import BeautifulSoup
import csv

print("SCRIPT STARTED")

url = "https://www.udemy.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

print("REQUEST DONE")
print("STATUS:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

print("TITLE:", soup.title.text.strip())

data = ["Udemy", "Per Course", "Varies", "200000+", "Yes", "No", "Global"]

with open("data/competitors.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(data)

print("UDemy row added successfully")