# 27,28 and 29 Python with MongoDB, API and Building an API  


from flask.cli import load_dotenv
from pymongo import MongoClient
from flask import Flask, render_template
import os
import requests


load_dotenv()
MONGODB_URI = os.environ.get('MONGODB_URI')  # set in your local .env file, never commit it
client=pymongo.MongoClient(MONGODB_URI)
db=client.test01
db.students.insert_one({'name':'Rui', 'age': 30, 'city':'Braga'})
print(client.list_database_names())

load_dotenv()

API_BASE='/api/v1.0/students'
CATS_URL='https://api.thecatapi.com/v1/breeds'
REQUIRED_FIELDS=('name', 'country', 'city', 'age', 'birthyear')

def get_collection():
    uri=os.environ.get('MONGODB_URI')
    if not uri:
        raise RuntimeError('MONGODB_URI not set in environment variables')
    client=MongoClient(uri, serverSelectionTimeoutMS=5000)
    db_name=os.environ.get('MONGODB_DB_NAME', 'test01')
    return client[db_name]['students']

def create_app(students=None):
    app= Flask(__name__)
    app.config['STUDENTS']= students

    def coll():
        if app.config['STUDENTS'] is None:
            app.config['STUDENTS']= get_collection()
            return app.config['STUDENTS']

@app.route('/cats')
def cats():
    try:
        response=requests.get(CATS_URL, timeout=10)
        response.raise_for_status()
        breeds=response.json()[:10]
    except (requests.RequestException, ValueError):
        return render_template('cats.html', breeds=[], error='...'), 502
    return render_template('cats.html', breeds=breeds, error=None)

app = create_app()

if __name__ == '__main__':
    port= int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
