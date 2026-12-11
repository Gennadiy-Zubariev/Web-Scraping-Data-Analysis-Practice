import re

import pandas as pd

from config import DATA_DIR, EXPERIENCE_LEVELS, TECHNOLOGIES


def load_latest_vacancies() -> tuple[pd.DataFrame, str]:
    path = max(DATA_DIR.glob("vacancies_*.csv"))
    scraped_date = path.stem.removeprefix("vacancies_")
    return pd.read_csv(path), scraped_date


def count_technologies(vacancies: pd.DataFrame) -> pd.Series:
    texts = vacancies["title"] + " " + vacancies["description"]

    counts = {}
    for technology, patterns in TECHNOLOGIES.items():
        counts[technology] = 0
        for text in texts:
            if any(
                re.search(pattern, text, re.IGNORECASE)
                for pattern in patterns
            ):
                counts[technology] += 1

    return pd.Series(counts).sort_values(ascending=False)


def count_by_experience(vacancies: pd.DataFrame) -> pd.DataFrame:
    table = {"all": count_technologies(vacancies)}
    for experience in EXPERIENCE_LEVELS:
        level_vacancies = vacancies[vacancies["experience"] == experience]
        table[experience] = count_technologies(level_vacancies)

    return pd.DataFrame(table).sort_values("all", ascending=False)


def load_history() -> pd.DataFrame:
    history = {}
    for path in sorted(DATA_DIR.glob("vacancies_*.csv")):
        vacancies = pd.read_csv(path)
        scraped_date = path.stem.removeprefix("vacancies_")
        counts = count_technologies(vacancies)
        history[scraped_date] = counts / len(vacancies) * 100

    return pd.DataFrame(history).T
