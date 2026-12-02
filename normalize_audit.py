"""Нормализация журнала audit_messy.log.

Правила (порядок обоснован):
1) схлопывание пробелов и табуляций;
2) удаление двойных запятых (,, -> ,);
3) приведение всех кавычек к одинарным;
4) обрезка пробелов вокруг полей.
Исходный файл не изменяется, результат пишется в before_after.csv.
"""

from __future__ import annotations

import csv
import re

SRC = "audit_messy.log"
OUT = "before_after.csv"

_WS_RE = re.compile(r"[ \t]+")
_DOUBLE_COMMA_RE = re.compile(r",\s*,")
_QUOTES_RE = re.compile(r"[\"«»“”]")


def normalize_line(line: str) -> str:
    """Нормализует одну строку журнала."""
    line = line.strip()
    line = _WS_RE.sub(" ", line)
    line = _DOUBLE_COMMA_RE.sub(",", line)
    line = _QUOTES_RE.sub("'", line)
    # убираем пробелы вокруг запятых
    line = re.sub(r"\s*,\s*", ", ", line)
    return line


def parse_line(line: str) -> tuple[str, str, str]:
    """Разбирает нормализованную строку на (level, timestamp, message)."""
    parts = [p.strip() for p in line.split(",", 2)]
    if len(parts) < 3:
        return parts[0], "", ", ".join(parts[1:])
    return parts[0], parts[1], parts[2]


def main() -> None:
    with open(SRC, encoding="utf-8-sig") as f:
        originals = [ln.rstrip("\n") for ln in f if ln.strip()]

    rows = []
    for src in originals:
        norm = normalize_line(src)
        rows.append({"before": src, "after": norm})

    with open(OUT, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["before", "after"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Обработано строк: {len(rows)}. Результат: {OUT}")


if __name__ == "__main__":
    main()