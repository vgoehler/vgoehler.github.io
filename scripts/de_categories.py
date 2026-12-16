"""Write German copies of the shared lists to data/de/, with translated categories.

The lists in data/ keep English category names. The German pages read the
copies, so their category filter shows German names. Only the categories
line of each entry is touched; everything else is copied as it is.
"""
from pathlib import Path

CATEGORIES = {
    # publications
    "Conference paper": "Konferenzbeitrag",
    "Workshop paper": "Workshopbeitrag",
    "Poster": "Poster",
    "Demo": "Demo",
    "Abstract": "Abstract",
    "Preprint": "Preprint",
    # talks
    "Research": "Forschung",
    "Teaching & SoTL": "Lehre & SoTL",
    "Outreach": "Schulen und Öffentlichkeit",
    "Study information": "Studieninformation",
}

ROOT = Path(__file__).resolve().parent.parent


def translate_line(line: str) -> str:
    head, sep, rest = line.partition("categories: [")
    if not sep:
        return line
    names = [n.strip() for n in rest.rstrip().rstrip("]").split(",")]
    missing = [n for n in names if n not in CATEGORIES]
    if missing:
        raise SystemExit(f"no German name for category {missing}, add it to {__file__}")
    return f"{head}categories: [{', '.join(CATEGORIES[n] for n in names)}]\n"


def main() -> None:
    out_dir = ROOT / "data" / "de"
    out_dir.mkdir(exist_ok=True)
    for name in ("publications.yml", "talks.yml"):
        lines = (ROOT / "data" / name).read_text(encoding="utf-8").splitlines(keepends=True)
        (out_dir / name).write_text("".join(translate_line(l) for l in lines), encoding="utf-8")


if __name__ == "__main__":
    main()
