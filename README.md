==============================================================

 ПРОЕКТ edu_pip: обработка заявок платформы «НОРД-Класс»
 
 Инструкция по запуску простым языком
 
==============================================================

О ЧЕМ ЭТОТ ПРОЕКТ

Платформа принимает заявки студентов на курсы. Внешний оператор присылает
«сырой» файл: в нем есть и правильные строки, и ошибочные. Проект проверяет
каждую строку и объясняет каждый отказ, загружает хорошие заявки в базу
данных, строит аналитический отчет, выгружает итоги в две внешние системы
(одна принимает JSON, другая — XML) и сопровождается автоматическими тестами.

Проект разбит на этапы, как и в задании: отчет в Jupyter, очередь проверки,
валидаторы и нормализация журнала, база данных с транзакциями, ETL и обмен
данными, класс заявки с историей, тесты с разбором дефектов и кодировками.

ЧТО НУЖНО ДЛЯ ЗАПУСКА

1. Python 3.10 или новее (в Windows при установке отметьте «Добавить Python в PATH»).
2. Скрипты проекта работают на стандартной библиотеке Python.
   Для аналитического отчета (itog_kont.ipynb) нужны pandas и notebook.

   Подготовка окружения (PowerShell, из папки проекта):
   python -m venv .venv
   .venv\Scripts\activate
   python -m pip install -r requirements.txt

ВАЖНО ОТНОСИТЕЛЬНО ИСХОДНЫХ ДАННЫХ

Файлы в папке data/ (и корне проекта) — это исходники. Проект их НИКОГДА 
не меняет. Все результаты появляются в папке results/.
Если удалить results/, при следующем запуске все будет создано заново.

КАК ЗАПУСТИТЬ С НУЛЯ (одна команда)

   python run_all.py

Он сам удалит results/, выполнит все шаги по порядку, сохранит лог тестов
в results/tests_green_log.txt, создаст отчет-тетрадь (если установлен Jupyter),
покажет чек-лист файлов и проверит, что исходные данные не изменились.

ТЕ ЖЕ ШАГИ ПО ОТДЕЛЬНОСТИ

   python create_db.py          схема edu.db и справочники студентов и курсов
   python batch_load.py         протокол commit/rollback (results/transaction_protocol.txt)
   python etl_import.py         проверка заявок и загрузка в базу; rejected_enrollments.csv
                                и etl_report.txt. Можно запускать много раз: дубликатов не будет
   python export_data.py        report.json и report.xml, сверка между собой,
                                разбор «неправильных» внешних ответов (пустой, HTML, битый JSON)
   python review_queue.py       очередь проверки двумя способами, доказательство совпадения
   python normalize_audit.py    чистка журнала: before_after.csv, expected_actual.csv
   python demo.py               класс Enrollment: переходы статуса, защита журнала
   python unicode_diagnostics.py таблица диагностики кодировок CP1251 и UTF-8
   python performance_check.py  замеры timeit: results/performance.txt
   python -m unittest -v test_validators test_enrollment test_report
                                тесты, в конце должно быть OK
   Отчет: открыть itog_kont.ipynb, перезапустить ядро, затем запустить все.

КОНТРОЛЬНЫЕ ЦИФРЫ (что должно получиться)

   ETL: прочитано 19, принято 10, отклонено 9 (8 ошибочных строк и 1 дубликат);
   у каждой отклоненной строки есть причина.
   Повторный ETL: новых строк 0, в базе уже было 10, в базе по-прежнему 10 заявок.
   Транзакции: пакет с ошибкой откатился целиком (было 1 строка, внутри транзакции — 3, после отката снова 1); тот же пакет без ошибки зафиксирован (3 строки).
   Выгрузки: строк агрегата 8; JSON и XML совпадают с внутренней структурой.
   Внешний ответ: пустой ответ и HTML вместо JSON отсекаются ДО json.loads.
   Очередь: 7 заявок; оба способа дают одинаковый результат, данные не изменены.
   Журнал: 8 строк, все разобраны; в expected_actual.csv несовпадений 0.
   Кодировки: CP1251-файл после перекодировки совпадает с эталоном UTF-8.
   Тесты: 46 тестов (22 + 11 + 13), статус OK.
   Отчет: 19 заявок, 8 некорректных, 10 готовы к загрузке, средняя продолжительность 38,7 ч.

ЧТО ГДЕ ЛЕЖИТ

Код (корень проекта):
   run_all.py                   запуск всего проекта одной командой
   itog_kont.ipynb              этап 1: аналитический отчет с выводами
   review_queue.py              этап 2: очередь проверки, два пайплайна
   validators.py, normalize_audit.py этап 3: проверка заявок и чистка журнала
   create_db.py, queries.py, batch_load.py этап 4: база данных и транзакции
   etl_import.py, export_data.py этап 5: ETL, JSON и XML, внешние ответы
   enrollment.py, demo.py       этап 6: класс заявки с историей
   fixed_report.py              этап 7: исправленный модуль отчетности
   test_validators.py, test_enrollment.py, test_report.py этап 7: тесты
   unicode_diagnostics.py, performance_check.py этап 7: кодировки и замеры
   requirements.txt             зависимости (pandas, notebook)

Документы (корень проекта):
   schema_notes.md, exchange_scheme.md, class_diagram.md, incident_report.md,
   encoding_report.md, README.txt

Результаты (results/, создается автоматически):
   edu.db, rejected_enrollments.csv, etl_report.txt, report.json, report.xml,
   pipeline_comparison.md, before_after.csv, expected_actual.csv,
   transaction_protocol.txt, diagnostic_table.csv, names_converted_utf8.txt,
   performance.txt, tests_green_log.txt

Исходные данные (data/ и корень, не изменяются):
   enrollments_raw.csv, students.csv, courses.csv, audit_messy.log,
   api_response_error.html, buggy_report.py, names_cp1251.txt, names_utf8.txt

ДОПУЩЕНИЯ (в задании не заданы, приняты здесь)

   - Допустимые статусы: new, on_review, enrolled, completed, cancelled (paused недопустим).
   - Переходы статуса описаны в enrollment.py (ALLOWED_TRANSITIONS).
   - В очередь на проверку попадают заявки new и on_review, порядок: created_date, enrollment_id.
   - Очередь строится по необработанным данным, без предварительной проверки валидаторами.
