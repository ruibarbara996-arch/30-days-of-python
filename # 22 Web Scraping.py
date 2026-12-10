# 22 Web Scraping

$pip install requests
$pip install beautifulsoup4

import requests
from bs4 import BeautifulSoup

url = 'http://www.bu.edu/president/boston-university-facts-stats/'
response= requests.get(url, headers={'User-Agent':'Mozilla/5.0'})

if response==200:
    print(response.status_code)
else:
    raise ValueError('The website is not opening...')


soup= BeautifulSoup(response.content,'html.parser')
for tag in soup.find_all(['h2','h3','li','p'])[:40]:
    print(tag.name, '|', tag.get_text(strip=True))


#2
from bs4 import BeautifulSoup
import json
import requests

def save_json(datafiles,filename):
    with open(filename , 'w', encoding='utf-8') as f:
        json.dump(datafiles ,f, ensure_ascii=False,indent=4)

response=requests.get('https://archive.ics.uci.edu/ml/datasets.php')
soup = BeautifulSoup(response.content,'html.parser')

table=soup.find_all('table',{'cellpadding': '3'})[0]
rows = table.find_all('tr')

headers = [td.get_text(strip=True) for td in rows[0].find_all('td')]

data = []
for row in rows[1:]:
    cells = [td.get_text(strip=True) for td in row.find_all('td')]
    if len(cells)==len(headers):
        data.append(dict(zip(headers, cells)))

save_json(data, 'uci_databases.json')
print(len(data))

#file not found, criar uma if else condition

#3
import requests
from bs4 import BeautifulSoup
import pandas as pd

url = 'https://en.wikipedia.org/wiki/List_of_presidents_of_the_United_States'
response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0 (learning project)'})
print(response.status_code)

soup=BeautifulSoup(response.content,'html.parser')
table=soup.find_all('table', {'class':'wikitable'})

rows=[]
for tr in table.find_all('tr'):
    cells=[c.get_text('', strip=True) for c in tr.find_all(['th','td'])]
    if cells:
        rows.append(cells)

save_json(rows, 'us_presidents.json')
print(rows[:3])