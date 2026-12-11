# Amazon Prime Video Scraper & Synopsis Analyzer

An automated Python web scraping and text visualization project that collects movie and series metadata from **Amazon Prime Video**, exports the structured data to CSV, and generates rating-tier word clouds from show synopses.

## Overview

This project automates browsing the Amazon Prime Video storefront using **Selenium**, extracts title details from individual listing pages with **BeautifulSoup**, stores the results in **`PrimeVid.csv`** using **pandas**, and visualizes common synopsis keywords across rating brackets using **WordCloud** and **Matplotlib**.

### What It Does

1. **Discovers Listings**: Opens the Amazon Prime Video storefront and gathers unique `/gp/video/detail/` links.
2. **Extracts Metadata**: Visits each listing page and scrapes:
   - **Title**
   - **Rating**
   - **Synopsis**
3. **Exports Dataset**: Saves all collected entries into `PrimeVid.csv`.
4. **Visualizes Synopsis Themes**: Splits the dataset into three rating tiers and saves word cloud images:
   - `below6.png` — Titles rated below `6.0`
   - `6to7.png` — Titles rated between `6.0` and `7.9`
   - `above8.png` — Titles rated `8.0` and above

## Tech Stack

- **Python 3**
- **Selenium** — Browser automation for dynamic storefront rendering
- **BeautifulSoup4** — HTML parsing and metadata extraction
- **pandas** — Tabular data structuring and CSV export
- **WordCloud & Matplotlib** — Synopsis keyword visualization

## Project Structure

```text
Amazon-Prime/
├── main.py             # Scraper and word cloud generation script
├── PrimeVid.csv        # Sample scraped dataset (Title, Rating, Synopsis)
├── below6.png          # Word cloud for titles rated < 6.0
├── 6to7.png            # Word cloud for titles rated 6.0 – 7.9
├── above8.png          # Word cloud for titles rated >= 8.0
├── requirements.txt    # Python dependencies
├── .gitignore          # Ignored cache, IDE, and driver files
└── README.md           # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8+
- Google Chrome installed locally (Selenium 4+ resolves ChromeDriver automatically via Selenium Manager)

### Installation

```bash
git clone https://github.com/sakxhamm/Amazon-Prime.git
cd Amazon-Prime
pip install -r requirements.txt
```

### Usage

```bash
python main.py
```

Running the script launches Chrome, scrapes available storefront titles, writes `PrimeVid.csv`, and generates updated word cloud PNGs in the project root.

## Sample Output

### Dataset (`PrimeVid.csv`)

| Title | Rating | Synopsis (Excerpt) |
| --- | --- | --- |
| Dora And The Lost City Of Gold | 6.1 | When her parents disappear in search of the Lost City of Gold... |
| Ava | 5.3 | Ava (Jessica Chastain) is a deadly assassin who works for a black ops organization... |
| All or Nothing: Tottenham Hotspur | 8.3 | Go behind the scenes of Tottenham Hotspur Football Club... |
| My Spy | 6.3 | My Spy follows JJ, a hardened CIA operative (Dave Bautista)... |

### Rating-Tier Word Clouds

| Rating < 6.0 (`below6.png`) | Rating 6.0 – 7.9 (`6to7.png`) | Rating >= 8.0 (`above8.png`) |
| :---: | :---: | :---: |
| ![Below 6 WordCloud](below6.png) | ![6 to 7 WordCloud](6to7.png) | ![Above 8 WordCloud](above8.png) |

## Notes

- Amazon Prime Video frequently updates its frontend markup; if fields return empty, inspect the page DOM and update `TITLE_SELECTOR`, `RATING_SELECTOR`, and `SYNOPSIS_SELECTOR` in `main.py`.
- Intended for educational and data-analysis purposes.

## Author

- **sakxhamm** — [GitHub](https://github.com/sakxhamm)
