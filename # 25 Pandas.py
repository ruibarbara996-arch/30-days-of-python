# 25 Pandas

#1
import pandas as pd

df=pd.read_csv('hacker_news.csv')

print(df.head(5))
print(df.tail(5))

titles=df['title']
print(titles)

print(df.describe())
print(df.shape)

python_titles=titles[titles.str.contains('python', case=False, na=False)]
js_titles=titles[titles.str.contains('javascript', case=False, na=False)]

print(python_titles)
print(js_titles)