import httpx
from bs4 import BeautifulSoup

from config import BASE_URL, CATEGORY, FIRST_PAGE_SIZE, XHR_URL
from scraper.models import Vacancy


def parse_vacancy_urls(html: str) -> list[str]:
    soup = BeautifulSoup(html, "lxml")
    links = soup.select("li.l-vacancy a.vt")
    vacancy_urls = []
    for link in links:
        vacancy_urls.append(link["href"].split("?")[0])
    return vacancy_urls


async def get_vacancy_urls(
    client: httpx.AsyncClient, experience: str
) -> list[str]:
    params = {"category": CATEGORY, "exp": experience}

    response = await client.get(BASE_URL, params=params)
    response.raise_for_status()
    urls = parse_vacancy_urls(response.text)

    if len(urls) >= FIRST_PAGE_SIZE:
        headers = {"Referer": str(response.url)}
        last = False
        while not last:
            data = {
                "csrfmiddlewaretoken": client.cookies.get("csrftoken"),
                "count": len(urls),
            }
            response = await client.post(
                XHR_URL, params=params, data=data, headers=headers
            )
            response.raise_for_status()
            result = response.json()
            urls += parse_vacancy_urls(result["html"])
            last = result["last"]

    return list(dict.fromkeys(urls))


def parse_vacancy(html: str, url: str, experience: str) -> Vacancy | None:
    soup = BeautifulSoup(html, "lxml")

    title_tag = soup.select_one("h1.g-h2")
    description_tag = soup.select_one(".b-typo.vacancy-section")
    if title_tag is None or description_tag is None:
        return None

    salary_tag = soup.select_one(".salary")
    salary = None
    if salary_tag is not None:
        salary = salary_tag.get_text(strip=True).replace("\xa0", " ")

    description = description_tag.get_text(" ", strip=True)

    return Vacancy(
        id=int(url.rstrip("/").split("/")[-1]),
        url=url,
        title=title_tag.get_text(strip=True),
        salary=salary,
        experience=experience,
        description=description.replace("\xa0", " "),
    )
