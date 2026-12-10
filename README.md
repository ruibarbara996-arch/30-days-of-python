# 30 Days to Learn Python

My hands-on practice files from the **30 Days of Python** challenge, built while learning Python from scratch. Each file covers one day or topic, with exercises written and tested along the way.

I'm an investment consultant (MiFID II licensed) learning to code so I can build fintech and AI tools, including trading and portfolio-analysis software. This repository is the foundation for that.

## What's covered

| Days | Topics |
|------|--------|
| 1-4 | Introduction, variables, operators, strings |
| 5-8 | Lists, tuples, sets, dictionaries |
| 9-12 | Conditionals, loops, functions, modules |
| 13-16 | List comprehensions, higher-order functions, type errors, date and time |
| 17-20 | Exception handling, regular expressions, file handling, pip |
| 21-23 | Classes and objects, web scraping, virtual environments |
| 24-25 | Statistics (NumPy, SciPy), pandas |
| 26-29 | Flask web apps, MongoDB, working with APIs, building an API |

## Repository layout

```
.
├── # 01_Introduction.py ... # 27 Python with MongoDB.py   # one file per day/topic
├── python_for_web/        # Flask app (templates, static CSS)
├── 26 Python for web/     # earlier Flask practice
├── Resources/             # datasets and text files used by the exercises
├── hacker_news.csv        # data for the web-scraping/pandas exercises
├── requirements.txt
└── .env.example           # template for local secrets (see below)
```

## Getting started

Requires Python 3.10+.

```bash
git clone https://github.com/<your-username>/30-days-of-python.git
cd 30-days-of-python
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 "# 05 Lists.py"
```

### Running the MongoDB / Flask lesson

Lesson 27 needs a MongoDB connection string. It is read from an environment variable, never hardcoded:

```bash
cp .env.example .env
# then edit .env and add your own MONGODB_URI
```

## What I learned

- Python fundamentals: data types, control flow, functions, OOP
- Working with files, regular expressions and error handling
- Data analysis basics with pandas, NumPy, SciPy and matplotlib
- Scraping web pages with requests and BeautifulSoup
- Building small web apps and APIs with Flask and MongoDB
- Keeping secrets out of source code with environment variables

## Next steps

Following this I'm building a portfolio of projects: a backtesting engine, a portfolio risk dashboard, and an AI market analyst.

## License

MIT, see [LICENSE](LICENSE).
