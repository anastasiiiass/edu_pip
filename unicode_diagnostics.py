"""Диагностика кодировок CP1251 vs UTF-8."""

from __future__ import annotations

import csv
from pathlib import Path

CP = "names_cp1251.txt"
UTF = "names_utf8.txt"
OUT = "diagnostic_table.csv"


def read_cp1251(path: str) -> list[str]:
    """Явное чтение CP1251."""
    return Path(path).read_text(encoding="cp1251").splitlines()


def read_utf8_sig(path: str) -> list[str]:
    """Явное чтение UTF-8 с BOM (utf-8-sig)."""
    return Path(path).read_text(encoding="utf-8-sig").splitlines()


def diagnose(name: str, data: list[str]) -> dict:
    """Метрики по списку имён."""
    bad = [n for n in data if "\ufffd" in n or not n.strip()]
    return {
        "source": name,
        "lines": len(data),
        "replacement_chars": sum(n.count("\ufffd") for n in data),
        "empty_or_bad": len(bad),
        "sample": data[0] if data else "",
    }


def main() -> None:
    cp = read_cp1251(CP)
    utf = read_utf8_sig(UTF)
    rows = [diagnose("names_cp1251.txt (cp1251)", cp),
            diagnose("names_utf8.txt (utf-8-sig)", utf)]
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("Диагностика записана в", OUT)
    print("Списки совпадают:", cp == utf)


if __name__ == "__main__":
    main()
    
