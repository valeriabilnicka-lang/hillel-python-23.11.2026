# Генератор для читання CSV-файлу невеликими блоками

import csv

def read_sales(file_path, chunk_size=20):
    """
    Функція-генератор. Читає CSV-файл блоками по chunk_size рядків
    і віддає (yield) кожен блок як список рядків.

    Кожен рядок - це словник, наприклад:
    {"id": "1", "product": "Laptop", "category": "Electronics",
     "quantity": "2", "price": "1000.00", "status": "completed"}
    """
    # with open(...) - відкриваємо файл. Після виходу з блоку with
    # Python сам закриє файл, навіть якщо станеться помилка.
    with open(file_path, "r", encoding="utf-8") as file:

        # DictReader читає файл ПОРЯДКОВО (а не весь одразу)
        # і перетворює кожен рядок на словник, де ключі - це назви колонок
        # із заголовка: id, product, category, quantity, price, status
        reader = csv.DictReader(file)

        chunk = []  # тут буде поточний блок (не більше 20 рядків)

        for row in reader:
            chunk.append(row)

            # Коли набрали 20 рядків - віддаємо блок
            if len(chunk) == chunk_size:
                # yield "віддає" блок і ставить функцію на паузу.
                # Коли main.py попросить наступний блок, функція
                # продовжить роботу з цього місця.
                yield chunk
                chunk = []  # починаємо новий порожній блок, старий забуваємо

        # Якщо в кінці файлу залишилось менше 20 рядків - віддаємо і їх
        if len(chunk) > 0:
            yield chunk
