# 20 PIP.py

#1
import re
import requests
from collections import Counter

url='http://www.gutenberg.org/files/1112/1112.txt'
text=requests.get(url).text


words=re.findall(r'\b[a-z]+\b',text.lower())
print(Counter(words).most_common(10))

#2
import re
import requests
import statistics

response=requests.get('https://api.thecatapi.com/v1/breeds')

if response.status_code==200:
    cats=response.json()
    print(cats[0])
else:
    print(f'Request failed: {response.status_code}: {response.text}')


def midpoint(text):
    nums = [float(n) for n in re.findall(r'\d+(?:\.\d+)?',  text)]
    return sum(nums)/len(nums)

weights=[midpoint(c['weight']['metric']) for c in cats]
lifespans=[midpoint(c['lifespan']['metric']) for c in cats]

def describe(values):
    return {
        'min': min(values),
        'max': max(values),
        'stdev': statistics.stdev(values),
        'mean': round(statistics.mean(values)),
        'median': statistics.median(values)
    }

print(describe(weights))
print(describe(lifespans))

#3
import json
from collections import Counter

with open('/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/countries_data.json', encoding='utf-8') as f:
    data =json.load(f)

top10= sorted(data, key=lambda c: c['population'], reverse=True) [:10]
print([c['name'] for c in top10])

languages = Counter(lang for c in data for lang in c['languages'])

print(len(languages))
print(languages.most_common(10))

#4
import requests
from bs4 import BeautifulSoup

url="https://archive.ics.uci.edu/ml/datasets.php"
response=requests.get(url)
print(response.status_code)

soup = BeautifulSoup(response.text, 'html.parser')
for link in soup.find_all('a')[:20]:
    print(link.get_text(strip=True), link.get('href'))