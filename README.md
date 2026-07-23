# ScrappingProject

Python web scraping project for collecting laptop product data from a public e-commerce catalogue.

The project uses Selenium with `undetected-chromedriver` to browse product listing pages and exports structured data to CSV files for comparison between new and used offers.

## Features

- Scrapes laptop names, categories, prices, ratings and product links.
- Separates new offers and used offers.
- Exports results to CSV files:
  - `neuf.csv`
  - `occasion.csv`
- Uses random delays between actions to avoid aggressive request patterns.

## Tech Stack

- Python 3.12
- Selenium
- undetected-chromedriver
- pandas

## Installation

```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

Run the scraper for new offers:

```bash
python scrapAm.py
```

Run the scraper for used offers:

```bash
python scrapOccas.py
```

## Output

The scripts generate CSV files containing product information such as:

- name
- category
- product state
- old price
- current price
- rating
- product link

## Responsible Use

This project is for educational and portfolio purposes. Use scraping responsibly, respect website terms of service, avoid excessive traffic, and do not collect personal or confidential data.
