Скрипт автоматического запуска всего ETL-конвейера edu_pipeline.

Выполняет этапы 2-7 последовательно.
Ноутбук (этап 1) запускается отдельно.
"""

import os
import shutil
import subprocess
import sys

RESULTS_DIR = "results"

STEPS = [
    ("Этап 2: Очередь проверки заявок", "review_queue.py"),
    ("Этап 3: Нормализация журнала", "normalize_audit.py"),
    ("Этап 4: Создание схемы БД", "create_db.py"),
    ("Этап 4: Тестирование транзакций (rollback)", "batch_load.py"),
    ("Этап 5: ETL-загрузка данных в БД", "etl_import.py"),
    ("Этап 5: Экспорт в JSON и XML", "export_data.py"),
    ("Этап 6: Демонстрация класса Enrollment", "demo.py"),
    ("Этап 7: Диагностика кодировок", "unicode_diagnostics.py"),
    ("Этап 7: Проверка производительности", "performance_check.py"),
    ("Этап 7: Исправленный модуль отчетности", "fixed_report.py"),
    ("Этап 7: Модульные тесты (unittest)", None),
]

TEST_MODULES = [
    "test_validators",
    "test_enrollment",
    "test_report",
]


def run_script(description, script_name):
    """Запускает Python-скрипт и проверяет код возврата."""
    print(f"\n{'=' * 60}")
    print(f" {description}")
    print(f"{'=' * 60}")

    if script_name is None:
        cmd = [
            sys.executable, "-m", "unittest", "-v",
            *TEST_MODULES,
        ]
    else:
        cmd = [sys.executable, script_name]

    try:
        result = subprocess.run(cmd, check=True)
        print(f" УСПЕШНО: {description}")
        return True
    except subprocess.CalledProcessError as error:
        print(f" ОШИБКА при выполнении: {description}")
        print(f"Код возврата: {error.returncode}")
        return False
    except FileNotFoundError:
        target = script_name if script_name else "модули тестов"
        print(f" ОШИБКА: Не найден файл или модуль: {target}")
        return False


def run_tests_with_log():
    """Запускает unittest и сохраняет полный вывод в results/tests_green_log.txt."""
    print(f"\n{'=' * 60}")
    print(" Этап 7: Модульные тесты (unittest)")
    print(f"{'=' * 60}")

    os.makedirs(RESULTS_DIR, exist_ok=True)
    log_path = os.path.join(RESULTS_DIR, "tests_green_log.txt")

    cmd = [
        sys.executable, "-m", "unittest", "-v",
        *TEST_MODULES,
    ]

    try:
        with open(log_path, "w", encoding="utf-8") as log_file:
            result = subprocess.run(
                cmd,
                stdout=log_file,
                stderr=subprocess.STDOUT,
                check=True,
            )

        with open(log_path, "r", encoding="utf-8") as log_file:
            print(log_file.read())

        print(f" УСПЕШНО: тесты пройдены, лог сохранен в {log_path}")
        return True

    except subprocess.CalledProcessError as error:
        print(f" ОШИБКА: тесты не пройдены. Код возврата: {error.returncode}")
        print(f"Подробности смотрите в {log_path}")
        return False


def clean_results():
    """Удаляет папку результатов, чтобы каждый запуск создавал их заново."""
    if os.path.exists(RESULTS_DIR):
        shutil.rmtree(RESULTS_DIR)
        print(f" Папка {RESULTS_DIR}/ удалена для чистого запуска.")


def main():
    print(" ЗАПУСК ПОЛНОГО КОНВЕЙЕРА edu_pipeline")
    print(f"Рабочая директория: {os.getcwd()}")

    required_files = [
        "etl_import.py",
        "review_queue.py",
        "normalize_audit.py",
        "create_db.py",
        "batch_load.py",
        "export_data.py",
        "demo.py",
        "unicode_diagnostics.py",
        "performance_check.py",
        "fixed_report.py",
        "test_validators.py",
        "test_enrollment.py",
        "test_report.py",
    ]

    missing = [name for name in required_files if not os.path.exists(name)]

    if missing:
        print(" ОШИБКА: отсутствуют файлы проекта:")
        for name in missing:
            print(f" - {name}")
        print("Запустите скрипт из корня проекта.")
        sys.exit(1)

    clean_results()

    success_count = 0

    for description, script_name in STEPS:
        if script_name is None:
            success = run_tests_with_log()
        else:
            success = run_script(description, script_name)

        if success:
            success_count += 1
        else:
            print("\n КОНВЕЙЕР ОСТАНОВЛЕН ИЗ-ЗА ОШИБКИ.")
            print("Исправьте ошибку в скрипте выше и запустите run_all.py снова.")
            sys.exit(1)

    print(f"\n{'=' * 60}")
    print(f" ВСЕ ЭТАПЫ УСПЕШНО ЗАВЕРШЕНЫ! ({success_count}/{len(STEPS)})")
    print(f"{'=' * 60}")
    print("Проверьте появившиеся файлы в results/:")
    print("- edu.db")
    print("- rejected_enrollments.csv")
    print("- etl_report.txt")
    print("- report.json")
    print("- report.xml")
    print("- pipeline_comparison.md")
    print("- before_after.csv")
    print("- expected_actual.csv")
    print("- transaction_protocol.txt")
    print("- diagnostic_table.csv")
    print("- names_converted_utf8.txt")
    print("- performance.txt")
    print("- tests_green_log.txt")
    print("\nОтдельно откройте itog_kont.ipynb, перезапустите ядро")
    print("и выполните все ячейки через Run All.")


if __name__ == "__main__":
    main()
