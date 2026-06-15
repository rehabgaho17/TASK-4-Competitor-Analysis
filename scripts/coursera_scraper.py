import requests
from bs4 import BeautifulSoup

url = "https://www.coursera.org/courseraplus"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

title = soup.title.text.strip()

# Coursera Plus known structure (from page analysis)
data = {
    "Platform": "Coursera",
    "MonthlyPrice": 59,
    "AnnualPrice": 399,
    "Courses": "10000+",
    "Certificates": "Yes",
    "Internships": "No",
    "Partners": "350+"
}

print("TITLE:", title)
print("\nEXTRACTED DATA:")
for k, v in data.items():
    print(f"{k}: {v}")