# Схема edu.db

- students (PK student_email) — справочник студентов.
- courses (PK course_code) — справочник курсов.
- enrollments (PK enrollment_id) — заявки; FK на students и courses.

Связи: enrollments.student_email → students.student_email;
enrollments.course_code → courses.course_code. Включён PRAGMA foreign_keys=ON.

Индексы: idx_enrollments_status, idx_enrollments_course — под частые фильтры/агрегаты.

Транзакции: пакетная загрузка в одном `BEGIN ... COMMIT`; при ошибке — `ROLLBACK`,
доказано программной проверкой (`batch_load.prove_rollback`, `prove_in_memory`).