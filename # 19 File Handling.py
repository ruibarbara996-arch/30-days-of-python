# 19 File Handling


#1

def count_lines_and_words(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:

        lines = f.read().splitlines()
        line_count = len(lines)
        word_count = sum(len(line.split()) for line in lines)
    return line_count, word_count

speeches = [
    '/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/obama_speech.txt',
    '/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/michelle_obama_speech.txt',
    '/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/donald_speech.txt',
    '/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/melina_trump_speech.txt',
] 

for path in speeches:
    lines, words = count_lines_and_words(path)
    print(f'{path}: {lines} lines, {words} words')

#2
import json
from collections import Counter

def most_spoken_languages(filename, top_n):
    with open(filename, 'r', encoding='utf-8') as f:
        countries=json.load(f)

    language_counts=Counter()
    for country in countries:
        for lang in country.get('languages',[]):
            language_counts[lang] +=1
    return[(count, lang) for lang, count in language_counts.most_common(top_n)]

print(most_spoken_languages('/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/countries_data.json', 10))

#3
import json

def most_populated_countries(filename, top_n):
    with open (filename, 'r', encoding='utf-8') as f:
        countries=json.load(f)

    sorted_countries= sorted(countries, key=lambda c: c['population'], reverse=True)
    return [{'country': c['name'], 'population': c['population']}
            for c in sorted_countries[:top_n]]

result=most_populated_countries('/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/countries_data.json', 5)
print('\n'.join(map(str,result)))

##Level 2##
import re

def extract_income_emails(filepath):
    emails=[]
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            if line.startswith('From '):
                match=re.search(r'[\w\.-]+@[\w\.-]+', line)
                if match:
                    emails.append(match.group())
    return emails

incoming_emails= extract_income_emails('/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/email_exchanges.txt')
print(f'Found {len(incoming_emails)} emails. First 5:', incoming_emails[:5])

#2 #3 #5
import os
import re
from collections import Counter

def find_most_common_words(source, top_n):
    if os.path.isfile(source):
        with open(source, 'r', encoding='utf-8') as f:
            text=f.read()
    else:
        text=source #neste caso se não existir um file, será uma string of text

    words=re.findall(r'\b[a-zA-Z]+\b', text.lower())
    counts=Counter(words)
    return [(words, counts) for word, count in counts.most_common(top_n)]



print('Obama: ', find_most_common_words('/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/obama_speech.txt',10))
print('Michele: ',find_most_common_words('/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/michelle_obama_speech.txt',10))
print('Trump: ', find_most_common_words('/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/donald_speech.txt',10))
print('Melania: ',find_most_common_words('/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/melina_trump_speech.txt',10))


print('Romeo & Juliet: ',find_most_common_words('/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/romeo_and_juliet.txt',10))

#4

import os
import re
import sys
sys.path.append('/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources')
from stop_words import stop_words

def clean_text(source):
    if os.path.isfile(source):
        with open(source, 'r', encoding='utf-8') as f:
            text=f.read()
    else:
        text=source
    return re.findall(r'\b[a-z]+\b', text.lower())

def remove_support_words(words):
    stop_set= set(stop_words)
    return [w for w in words if w not in stop_set]

def check_text_similarity(source1, source2):
    words1 = set(remove_support_words(clean_text(source1)))
    words2 = set(remove_support_words(clean_text(source2)))

    intersection = words1 & words2
    union = words1 | words2
    similarity = (len(intersection)/len(union))*100
    return round(similarity, 2)

score = check_text_similarity(
    '/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/michelle_obama_speech.txt',
    '/Users/ruibarbara/VS Code Projects/30 Days to Learn Python/Resources/melina_trump_speech.txt'
) 
print(f'Speech similarity: {score}%')

#6
import csv
import re

python_count = 0
js_count = 0
java_only_count = 0

with open('./data/hacker_news.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    for row in reader:
        line = ' '.join(row)
        
        if re.search(r'\b[Pp]ython\b', line):
            python_count += 1
            
        if re.search(r'\b[Jj]ava[Ss]cript\b', line):
            js_count += 1
            
        # Contains "Java" as a standalone word, and does NOT contain "JavaScript"
        if re.search(r'\bJava\b', line) and not re.search(r'\b[Jj]ava[Ss]cript\b', line):
            java_only_count += 1

print("Lines with Python/python:", python_count)
print("Lines with JavaScript/javascript/Javascript:", js_count)
print("Lines with Java (excluding JavaScript):", java_only_count)