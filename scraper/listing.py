import httpx
from bs4 import BeautifulSoup
from config import FIRST_PAGE_SIZE, XHR_URL, CATEGORY, BASE_URL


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
