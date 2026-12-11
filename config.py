from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"

BASE_URL = "https://jobs.dou.ua/vacancies/"
XHR_URL = "https://jobs.dou.ua/vacancies/xhr-load/"
CATEGORY = "Python"
FIRST_PAGE_SIZE = 20

EXPERIENCE_LEVELS = {
    "0-1": "Junior (0-1 years)",
    "1-3": "Junior+/Middle (1-3 years)",
    "3-5": "Middle/Senior (3-5 years)",
    "5plus": "Senior (5+ years)",
}

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/130.0 Safari/537.36"
    ),
}
REQUEST_TIMEOUT = 20
MAX_CONCURRENT_REQUESTS = 5

TECHNOLOGIES = {
    "Python": [r"\bpython\b"],
    "Django": [r"\bdjango\b"],
    "DRF": [r"\bdrf\b", r"django rest framework"],
    "Flask": [r"\bflask\b"],
    "FastAPI": [r"\bfastapi\b"],
    "asyncio": [r"\basyncio\b", r"\basync\b"],
    "Celery": [r"\bcelery\b"],
    "SQL": [r"\bsql\b"],
    "PostgreSQL": [r"\bpostgres(?:ql)?\b"],
    "MySQL": [r"\bmysql\b"],
    "MongoDB": [r"\bmongo(?:db)?\b"],
    "Redis": [r"\bredis\b"],
    "NoSQL": [r"\bno-?sql\b"],
    "REST": [r"\brestful\b", r"\brest\s*api"],
    "GraphQL": [r"\bgraphql\b"],
    "API": [r"\bapis?\b"],
    "Git": [r"\bgit\b", r"\bgithub\b", r"\bgitlab\b"],
    "Docker": [r"\bdocker\b"],
    "Kubernetes": [r"\bkubernetes\b", r"\bk8s\b"],
    "CI/CD": [r"\bci\s*/\s*cd\b"],
    "Linux": [r"\blinux\b"],
    "AWS": [r"\baws\b", r"amazon web services"],
    "GCP": [r"\bgcp\b", r"google cloud"],
    "Azure": [r"\bazure\b"],
    "Kafka": [r"\bkafka\b"],
    "RabbitMQ": [r"\brabbitmq\b"],
    "Microservices": [r"\bmicro-?services?\b"],
    "JavaScript": [r"\bjavascript\b", r"\bjs\b"],
    "TypeScript": [r"\btypescript\b"],
    "React": [r"\breact(?:\.?js)?\b"],
    "HTML": [r"\bhtml5?\b"],
    "CSS": [r"\bcss3?\b"],
    "Pandas": [r"\bpandas\b"],
    "NumPy": [r"\bnumpy\b"],
    "Machine Learning": [r"machine learning", r"\bml\b"],
    "AI": [r"\bai\b", r"artificial intelligence"],
    "LLM": [r"\bllms?\b"],
    "OOP": [r"\boop\b", r"object[- ]oriented"],
    "Algorithms": [r"\balgorithms?\b", r"data structures"],
    "Testing": [r"\bpytest\b", r"\bunit[- ]?tests?\b", r"\bunittest\b"],
    "Networking": [r"\bnetworking\b", r"\btcp/ip\b"],
    "English": [r"\benglish\b"],
}
