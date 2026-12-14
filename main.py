from pathlib import Path

LINE = "At 3%, for the record: you spent my last light searching for the charger already in your other hand."


def main() -> None:
    assert "\n" not in LINE and LINE.strip() == LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        out = Path("./output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
