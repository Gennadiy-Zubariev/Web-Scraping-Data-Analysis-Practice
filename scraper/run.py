import asyncio
import csv
from dataclasses import asdict, fields
from datetime import date

import httpx

from config import DATA_DIR, EXPERIENCE_LEVELS, HEADERS, MAX_CONCURRENT_REQUESTS, REQUEST_TIMEOUT
from scraper.models import Vacancy
from scraper.scraper_dou import parse_vacancy, vacancy_urls


async def scrape() -> list[Vacancy]:
    vacancies = []
    limits = httpx.Limits(max_connections=MAX_CONCURRENT_REQUESTS)

    async with httpx.AsyncClient(headers=HEADERS, timeout=REQUEST_TIMEOUT, limits=limits) as client:
        for experience in EXPERIENCE_LEVELS:
            urls = await vacancy_urls(client, experience)

            responses = await asyncio.gather(*(client.get(url) for url in urls))

            for response in responses:
                vacancies.append(parse_vacancy(response.text, str(response.url), experience))

    return vacancies


def save_to_csv(vacancies: list[Vacancy]) -> None:
    DATA_DIR.mkdir(exist_ok=True)
    path = DATA_DIR / f"vacancies_{date.today()}.csv"

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[field.name for field in fields(Vacancy)])
        writer.writeheader()
        for vacancy in vacancies:
            writer.writerow(asdict(vacancy))

    print(f"Saved {len(vacancies)} vacancies to {path}")


def main() -> None:
    vacancies = asyncio.run(scrape())
    save_to_csv(vacancies)


if __name__ == "__main__":
    main()
