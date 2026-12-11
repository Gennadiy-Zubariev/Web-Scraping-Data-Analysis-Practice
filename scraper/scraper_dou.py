import httpx
from bs4 import BeautifulSoup
from config import FIRST_PAGE_SIZE, XHR_URL, CATEGORY, BASE_URL
from scraper.models import Vacancy


def parse_vacancy_urls(html: str) -> list[str]:
    soup = BeautifulSoup(html, "lxml")
    links = soup.select("li.l-vacancy a.vt")
    vacancy_urls = []
    for link in links:
        vacancy_urls.append(link["href"].split("?")[0])
    return vacancy_urls


async def vacancy_urls(client: httpx.AsyncClient, experience: str) -> list[str]:
    params = {"category": CATEGORY, "exp": experience}

    response = await client.get(BASE_URL, params=params)
    urls = parse_vacancy_urls(response.text)

    if len(urls) >= FIRST_PAGE_SIZE:
        headers = {
            "Referer": str(response.url),
        }
        last = False
        while not last:
            data = {
                "csrfmiddlewaretoken": client.cookies.get("csrftoken"),
                "count": len(urls),
            }
            response = await client.post(XHR_URL, params=params, data=data, headers=headers)
            result = response.json()
            urls += parse_vacancy_urls(result["html"])
            last = result["last"]

    return list(dict.fromkeys(urls))


def parse_vacancy(html: str, url: str, experience: str) -> Vacancy:
    soup = BeautifulSoup(html, "lxml")

    title = soup.select_one("h1.g-h2").get_text(strip=True)

    salary_tag = soup.select_one(".salary")
    salary = salary_tag.get_text(
        strip=True
    ).replace("\xa0", " ") if salary_tag else None

    description = soup.select_one(
        ".b-typo.vacancy-section"
    ).get_text(" ", strip=True).replace("\xa0", " ")

    vacancy_id = int(url.rstrip("/").split("/")[-1])

    return Vacancy(
        id=vacancy_id,
        url=url,
        title=title,
        salary=salary,
        experience=experience,
        description=description,
    )
