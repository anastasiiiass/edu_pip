"""Демонстрация класса Enrollment."""

from enrollment import Enrollment


def main() -> None:
    e = Enrollment("EDU-202610-0005", "kozlov@example.com", "WD-300",
                   "on_review", 60)
    print("Старт:", e.status)
    e.status = "enrolled"
    print("После перехода:", e.status)
    try:
        e.status = "new"
    except ValueError as exc:
        print("Ожидаемый отказ:", exc)
    hist = e.history()
    hist.append(("hack", "x", None))  # не влияет на объект
    print("История (копия):", [(a, b) for a, b, _ in e.history()])
    print("Длина истории:", len(e.history()))


if __name__ == "__main__":
    main()