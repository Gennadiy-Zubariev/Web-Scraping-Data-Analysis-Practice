# Python Technologies Statistics

Which technologies are the most in demand for Python developers right now?

This project scrapes public Python vacancies from [jobs.dou.ua](https://jobs.dou.ua/vacancies/?category=Python)
and counts in how many vacancies each technology is mentioned, overall and separately
for every experience level (junior / middle / senior). Results are saved by date, so you can
track which technologies are growing in popularity and which are fading.

## Example results (2026-12-11, 91 vacancies)

![All vacancies](reports/2026-12-11/all.png)

| Junior (0-1 years) | Junior+/Middle (1-3 years) |
|---|---|
| ![0-1](reports/2026-12-11/0-1.png) | ![1-3](reports/2026-12-11/1-3.png) |
| **Middle/Senior (3-5 years)** | **Senior (5+ years)** |
| ![3-5](reports/2026-12-11/3-5.png) | ![5plus](reports/2026-12-11/5plus.png) |

History of the top technologies (% of vacancies per scraping date, grows with every run):

![History](reports/2026-12-11/history.png)

Some observations:
- **AI / LLM** are already among the top 3 and are mentioned in 76% of senior vacancies.
- **English** is required in 82% of senior vacancies but only in 25% of 1-3 years ones.
- **Git, Docker, SQL** are asked much more often at the 1-3 years level than for seniors,
  while seniors get **cloud** (AWS, GCP) and **frontend** (TypeScript, React) requirements.
- The junior (0-1) sample is small (6 vacancies), so treat it with care.
- The DOU Python category also contains QA, Data and Support positions that require Python.

## How it works

The project has two independent parts that communicate only through CSV files:

```
scraper/  ──►  data/vacancies_YYYY-MM-DD.csv  ──►  analysis/  ──►  reports/YYYY-MM-DD/*.png
```

**Scraping** (`scraper/`)
1. For every experience level (`0-1`, `1-3`, `3-5`, `5plus`) loads the DOU listing page
   and then the "More vacancies" endpoint (`POST /vacancies/xhr-load/`) until all vacancies
   are collected. No browser and no login: only public pages.
2. Loads all vacancy pages concurrently with `httpx` + `asyncio`
   (at most 5 requests at a time via `asyncio.Semaphore`, to be polite to the site).
3. Parses every page with BeautifulSoup and saves the raw data to `data/vacancies_YYYY-MM-DD.csv`.

**Analysis** (`analysis/`)
1. Reads the latest CSV and searches technologies (regex aliases from `config.py`)
   in the title and description. One vacancy counts once per technology.
2. Builds bar charts (overall and per experience level), a history chart from all CSVs,
   and a `technologies.csv` table in `reports/YYYY-MM-DD/`.

**Configuration** (`config.py`): DOU URLs, category, experience levels, HTTP settings,
paths and the `TECHNOLOGIES` dictionary. To track a new technology just add it there
and re-run the analysis — no new scraping needed.

```
├── main.py                 # runs the whole pipeline: scraping, then analysis
├── config.py               # settings and the list of technologies
├── scraper/
│   ├── models.py           # Vacancy dataclass
│   ├── scraper_dou.py      # vacancy links (listing + "More vacancies") and vacancy page parsing
│   └── run.py              # async scraping, saving to CSV
├── analysis/
│   ├── analyzer.py         # load CSVs, count technologies, history
│   ├── plots.py            # bar and history charts
│   └── run.py              # builds all reports
├── notebooks/analysis.ipynb
├── data/                   # scraped vacancies, one CSV per date
└── reports/                # charts, one folder per date
```

## How to run

Requires Python 3.10+.

```bash
git clone https://github.com/Gennadiy-Zubariev/Web-Scraping-Data-Analysis-Practice.git
cd Web-Scraping-Data-Analysis-Practice

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python main.py
```

`main.py` runs the whole pipeline in about 5 seconds:
1. scrapes vacancies → `data/vacancies_<today>.csv`
2. builds charts → `reports/<today>/`

Each part can also be run separately:

```bash
python -m scraper.run            # only scraping
python -m analysis.run           # only analysis of the already scraped data
```

Run `python main.py` regularly (e.g. once a week) to accumulate history.
Running it again on the same day overwrites that day's data and charts.
If a listing page cannot be loaded or no vacancies are collected, scraping stops
with an error and the existing CSV is left untouched. Single vacancies that fail
to load or parse are skipped with a message.

`analysis` always works with the newest CSV in `data/` and saves the charts into
a folder named after that CSV's date, so re-running only the analysis later
does not mix up dates.

To explore the data interactively:

```bash
jupyter notebook notebooks/analysis.ipynb
```

The notebook also compares junior and senior requirements and shows vacancies with a published salary.

## Disclaimer

Only public information is scraped: no authorization, no private data.
The number of requests is kept minimal (one request per listing page / vacancy).
