from datetime import date

from analysis.analyzer import (
    count_by_experience,
    load_history,
    load_latest_vacancies,
)
from analysis.plots import save_bar_chart, save_history_chart
from config import EXPERIENCE_LEVELS, REPORTS_DIR


def main() -> None:
    vacancies = load_latest_vacancies()
    table = count_by_experience(vacancies)

    report_dir = REPORTS_DIR / str(date.today())
    report_dir.mkdir(parents=True, exist_ok=True)

    save_bar_chart(
        table["all"],
        f"Technologies in DOU Python vacancies ({len(vacancies)} vacancies)",
        report_dir / "all.png",
    )
    for experience, label in EXPERIENCE_LEVELS.items():
        level_count = (vacancies["experience"] == experience).sum()
        save_bar_chart(
            table[experience],
            f"{label}: {level_count} vacancies",
            report_dir / f"{experience}.png",
        )

    table.to_csv(report_dir / "technologies.csv")

    history = load_history()
    save_history_chart(history, report_dir / "history.png")

    print(f"Charts saved to {report_dir}")


if __name__ == "__main__":
    main()
