import os 
import sys
import re
from collections import Counter
from flask import Flask, render_template, request 

app = Flask(__name__)

def analyze_text(text, top_n=10):
    words =re.findall(r'[a-zA-Z]+', text.lower())
    return {
            'characters': len(text),
            'words': len(words),
            'top_words': Counter(words).most_common(top_n),
    }

@app.route('/')

def home():
    techs = ['HTML', 'CSS', 'Flask','Python']
    return render_template('home.html', techs=techs, title='Home')

@app.route('/about')
def about():
    return render_template('about.html', name='Rui', title='About')

@app.route('/post', methods=['GET','POST'])
def post():
    if request.method == 'POST':
        content= request.form['content']
        return render_template('result.html', result=analyze_text(content), title='Result')
    return render_template('post.html', title='Text Analyzer')

if __name__ == '__main__':
    port = int(os.environ.get('PORT',5000))
    app.run(debug=True, port=port)

