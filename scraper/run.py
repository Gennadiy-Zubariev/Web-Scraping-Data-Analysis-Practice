import asyncio
import csv
from dataclasses import asdict, fields
from datetime import date

import httpx

from config import (
    DATA_DIR,
    EXPERIENCE_LEVELS,
    HEADERS,
    MAX_CONCURRENT_REQUESTS,
    REQUEST_TIMEOUT,
)
from scraper.models import Vacancy
from scraper.scraper_dou import get_vacancy_urls, parse_vacancy


async def fetch(
    client: httpx.AsyncClient, semaphore: asyncio.Semaphore, url: str
) -> httpx.Response:
    async with semaphore:
        return await client.get(url)


async def scrape() -> list[Vacancy]:
    vacancies = []
    semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)

    async with httpx.AsyncClient(
        headers=HEADERS, timeout=REQUEST_TIMEOUT
    ) as client:
        for experience in EXPERIENCE_LEVELS:
            urls = await get_vacancy_urls(client, experience)

            responses = await asyncio.gather(
                *(fetch(client, semaphore, url) for url in urls),
                return_exceptions=True,
            )

            for url, response in zip(urls, responses):
                if isinstance(response, Exception):
                    print(f"Skipped {url}: {response!r}")
                    continue
                if response.status_code != 200:
                    print(f"Skipped {url}: status {response.status_code}")
                    continue

                vacancy = parse_vacancy(response.text, url, experience)
                if vacancy is None:
                    print(f"Skipped {url}: title or description not found")
                    continue

                vacancies.append(vacancy)

    return vacancies


def save_to_csv(vacancies: list[Vacancy]) -> None:
    DATA_DIR.mkdir(exist_ok=True)
    path = DATA_DIR / f"vacancies_{date.today()}.csv"
    field_names = [field.name for field in fields(Vacancy)]

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=field_names)
        writer.writeheader()
        for vacancy in vacancies:
            writer.writerow(asdict(vacancy))

    print(f"Saved {len(vacancies)} vacancies to {path}")


def main() -> None:
    try:
        vacancies = asyncio.run(scrape())
    except (httpx.HTTPError, ValueError) as error:
        raise SystemExit(f"Scraping failed, CSV not saved: {error!r}")

    if not vacancies:
        raise SystemExit("No vacancies scraped, CSV not saved")

    save_to_csv(vacancies)


if __name__ == "__main__":
    main()
