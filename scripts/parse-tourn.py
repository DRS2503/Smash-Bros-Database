from bs4 import BeautifulSoup, Tag
import os

def get_table_data(file):
    #Gets content of html file
    with open(file, "r", encoding="utf-8") as f:
        content = f.read()


    soup = BeautifulSoup(content, 'html.parser')

    count = 1
    for row in soup.find_all("tr"):
        cells = row.find_all("td")
        if cells:
            row_contents = []  
            for cell in cells:
                if cell.get_text()  != "\n":
                    content = cell.get_text()
                    if content.startswith("\xa0"):
                        content = content[1:]
                    elif content.endswith("\n"):
                        content = content[:-1]

                    row_contents.append(content)
                    
            print(row_contents)


get_table_data("data/unfiltered/winners.html")
