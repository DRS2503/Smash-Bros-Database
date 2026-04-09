from bs4 import BeautifulSoup
import os

print(os.getcwd())

with open("data/unfiltered/top-majors.html", "r", encoding="utf-8") as f:
    content = f.read()

soup = BeautifulSoup(content, 'html.parser')

print(soup.find_all('td'))