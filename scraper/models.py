from dataclasses import dataclass


@dataclass
class Vacancy:
    id: int
    url: str
    title: str
    salary: str | None
    experience: str
    description: str


