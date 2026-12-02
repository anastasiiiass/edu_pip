# Схема базы данных `edu.db`

База данных построена на SQLite. Связи между таблицами обеспечивают целостность данных при загрузке.

## Таблица `students` (Справочник студентов)
| Поле | Тип | Ограничения | Описание |
| :--- | :--- | :--- | :--- |
| `email` | TEXT | PRIMARY KEY | Уникальный e-mail студента |
| `full_name` | TEXT | NOT NULL | ФИО студента |
| `phone` | TEXT | | Телефон |
| `reg_date` | TEXT | | Дата регистрации |

## Таблица `courses` (Справочник курсов)
| Поле | Тип | Ограничения | Описание |
| :--- | :--- | :--- | :--- |
| `code` | TEXT | PRIMARY KEY | Код курса (например, PY-101) |
| `title` | TEXT | NOT NULL | Название курса |
| `price` | REAL | | Стоимость |
| `default_format` | TEXT | | Формат по умолчанию |

## Таблица `enrollments` (Заявки на обучение)
| Поле | Тип | Ограничения | Описание |
| :--- | :--- | :--- | :--- |
| `id` | INTEGER | PRIMARY KEY AUTOINCREMENT | Уникальный ID заявки |
| `student_email` | TEXT | FOREIGN KEY | Ссылка на `students.email` |
| `course_code` | TEXT | FOREIGN KEY | Ссылка на `courses.code` |
| `status` | TEXT | NOT NULL | Статус заявки |
| `duration_hours` | REAL | CHECK >= 0 | Длительность в часах |

**Внешние ключи:**
* `enrollments.student_email` -> `students.email`
* `enrollments.course_code` -> `courses.code`

- students (PK student_email) — справочник студентов.
- courses (PK course_code) — справочник курсов.
- enrollments (PK enrollment_id) — заявки; FK на students и courses.

Связи: enrollments.student_email → students.student_email;
enrollments.course_code → courses.course_code. Включён PRAGMA foreign_keys=ON.

Индексы: idx_enrollments_status, idx_enrollments_course — под частые фильтры/агрегаты.

Транзакции: пакетная загрузка в одном `BEGIN ... COMMIT`; при ошибке — `ROLLBACK`,
доказано программной проверкой (`batch_load.prove_rollback`, `prove_in_memory`).