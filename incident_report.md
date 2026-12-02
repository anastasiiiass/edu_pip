# Протокол разбора дефектов buggy_report.py

## Дефект 1. average_duration падает на None
- Воспроизведение: строка с duration_hours = NULL → `TypeError`.
- Причина: `total + None`.
- Исправление: пропуск None, деление только по непустым.
- Регрессионный тест: `test_average_none_safe`.

## Дефект 2. top_courses сортирует по возрастанию
- Воспроизведение: топ-3 выдаёт редкие курсы.
- Причина: `sorted(...)` без `reverse=True`.
- Исправление: `reverse=True`.
- Регрессионный тест: `test_top_courses_desc`.

## Дефект 3. find_by_status мутирует входной список
- Воспроизведение: после вызова порядок rows изменился.
- Причина: `rows.sort(...)`.
- Исправление: comprehension без сортировки на месте.
- Регрессионный тест: `test_find_by_status_no_mutation`.

## Дефект 4. report_line падает на не-str
- Воспроизведение: enrollment_id = int → `TypeError`.
- Причина: конкатенация str + int.
- Исправление: f-string.
- Регрессионный тест: `test_report_line_type_safe`.

## Дефект 5. average_duration на пустом списке — ZeroDivisionError
- Воспроизведение: [] → ZeroDivisionError.
- Исправление: ранний return 0.0.
- Регрессионный тест: `test_average_empty`.