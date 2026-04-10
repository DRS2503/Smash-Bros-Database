from bs4 import BeautifulSoup, Tag
import os

#Print working dir to make sure paths are correct
print("\n")
print(os.getcwd() + "\n")

#Gets content of html file
with open("data/unfiltered/top-majors.html", "r", encoding="utf-8") as f:
    content = f.read()


soup = BeautifulSoup(content, 'html.parser')

count = 1
for row in soup.find_all("tr"):
    cells = row.find_all("td")
    if cells:
        row_contents = [cell.get_text() for cell in cells]
        print(row_contents)

