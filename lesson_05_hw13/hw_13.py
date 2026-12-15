# ДЗ 13. Паралельний пошук у файлах
# Шукаємо текст у кількох великих файлах:
# 1) послідовно; 2) паралельно - кожен файл в окремому процесі.

import multiprocessing
import os
import random
import re
import time

SEARCH_TEXT = "Python"          # текст, який шукаємо
FOLDER = "search_files"         # папка з файлами для пошуку
FILES_COUNT = 4                 # скільки файлів
LINES_IN_FILE = 300_000         # скільки рядків у кожному файлі


# Створення тестових файлів
# Файли програма створює сама
def create_test_files():
    words = ["Java", "SQL", "Python", "python", "PYTHON", "data", "server",
             "error", "user", "report", "request", "database", "file", "test", "code"]

    # Створюємо папку
    os.makedirs(FOLDER, exist_ok=True)

    file_names = []
    for i in range(1, FILES_COUNT + 1):
        file_name = os.path.join(FOLDER, f"file_{i}.txt")
        file_names.append(file_name)

        if os.path.exists(file_name):
            continue  # якщо файл уже є - пропускаємо

        print(f"Створюємо {file_name}...")
        with open(file_name, "w", encoding="utf-8") as file:
            for line_number in range(LINES_IN_FILE):
                # Кожен рядок - 8 випадкових слів через пробіл
                line_words = []
                for _ in range(8):
                    line_words.append(random.choice(words))
                file.write(" ".join(line_words) + "\n")

    return file_names


#  Пошук в 1му файлі
# Функція читає файл рядок за рядком і рахує:
# - у скількох рядках є шуканий текст;
# - скільки разів текст зустрівся всього.
# Поверта (назва файлу, кількість рядків, кількість входжень).
def search_in_file(file_name):
    lines_found = 0
    total_found = 0

    with open(file_name, "r", encoding="utf-8") as file:
        for line in file:   # читаємо по одному рядку, а не весь файл одразу
            # Шукаємо без урахування регістру: знайде і "Python", і "python", і "PYTHON".
            # re.findall повертає список усіх знайдених збігів у рядку.
            matches = re.findall(SEARCH_TEXT, line, re.IGNORECASE)
            count = len(matches)
            if count > 0:
                lines_found = lines_found + 1
                total_found = total_found + count

    return (file_name, lines_found, total_found)


# Результати пошуку
def print_results(results):
    for file_name, lines_found, total_found in results:
        print(f"{file_name}: знайдено '{SEARCH_TEXT}' у {lines_found} рядках, "
              f"всього {total_found} разів")


if __name__ == "__main__":
    file_names = create_test_files()
    print(f"Файли для пошуку: {file_names}")

    # Варіант 1. Послідовно
    print()
    print("========== Послідовний пошук ==========")
    start = time.time()

    results_sequential = []
    for file_name in file_names:
        results_sequential.append(search_in_file(file_name))

    sequential_time = time.time() - start
    print_results(results_sequential)
    print(f"Час: {sequential_time:.2f} сек")

    # Варіант 2. Кожен файл в окремому процесі
    # Процесам передаємо тільки назву файлу ,а кожен процес сам відкриває і читає свій файл.
    print()
    print("========== Паралельний пошук (multiprocessing) ==========")
    start = time.time()

    # processes=len(file_names) - стільки процесів, скільки файлів
    with multiprocessing.Pool(processes=len(file_names)) as pool:
        results_parallel = pool.map(search_in_file, file_names)

    parallel_time = time.time() - start
    print_results(results_parallel)
    print(f"Час: {parallel_time:.2f} сек")

    # Порівняння
    print()
    print("========== Порівняння ==========")
    print(f"Результати однакові: {results_sequential == results_parallel}")
    print(f"Послідовно:      {sequential_time:.2f} сек")
    print(f"Паралельно:      {parallel_time:.2f} сек")