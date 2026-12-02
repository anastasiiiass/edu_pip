# Схема обмена

Внутренняя БД (SQLite) -> агрегаты -> две внешние системы:
- система A: JSON (`report.json`), UTF-8, `ensure_ascii=False`;
- система B: XML (`report.xml`), UTF-8, xml_declaration=True.

Безопасность: перед `json.loads` проверяется, что ответ не HTML/пустой;
при HTML выбрасывается `ValueError` без падения ETL.