# ДЗ 14. Обчислення факторіалу великого числа
# Два варіанти: послідовний і з кількома процесами (multiprocessing),з вимірюванням часу виконання.

import multiprocessing
import sys
import time


N = 100_000                                   # рахуємо 100000
PROCESSES = multiprocessing.cpu_count()       # кількість процесів = кількість ядер

# Python 3.11+ за замовчуванням не дозволяє перетворювати в рядок числа,
# довші за 4300 цифр (захист від зависань). У нас буде майже півмільйона цифр,тому знімаємо це обмеження (0 = без обмежень).
sys.set_int_max_str_digits(0)


# Множить усі числа від start до end включно.
# Приклад: multiply_range((3, 5)) = 3 * 4 * 5 = 60
# Приймає  (start, end), бо pool.map передає у функцію один аргумент.
def multiply_range(numbers_range):
    start, end = numbers_range   # розпаковуємо кортеж у дві змінні
    result = 1
    for number in range(start, end + 1):
        result = result * number
    return result


# Ділить числа від 1 до n на parts проміжків.
# Приклад: split_range(10, 3) -> [(1, 3), (4, 6), (7, 10)]
def split_range(n, parts):
    part_size = n // parts
    ranges = []
    for i in range(parts):
        start = i * part_size + 1
        # Останній проміжок іде до самого n
        if i == parts - 1:
            end = n
        else:
            end = (i + 1) * part_size
        ranges.append((start, end))
    return ranges


# Коротко показує величезне число: кількість цифр, початок і кінець
def show_number(number):
    text = str(number)
    print(f"Кількість цифр: {len(text)}")
    print(f"Перші 30 цифр:  {text[:30]}")
    print(f"Останні 30 цифр: {text[-30:]}")


if __name__ == "__main__":
    print(f"Рахуємо {N}!  (кількість процесів: {PROCESSES})")

    # Варіант 1. Послідовно
    print()
    print("========== Послідовний варіант ==========")
    start = time.time()
    result_sequential = multiply_range((1, N))   # просто 1 * 2 * 3 * ... * N
    sequential_time = time.time() - start
    show_number(result_sequential)
    print(f"Час: {sequential_time:.2f} сек")

    #  Варіант 2. Кілька процесів
    print()
    print("========== Варіант з multiprocessing ==========")
    start = time.time()

    # Ділимо 1..N на проміжки - по одному на кожен процес
    ranges = split_range(N, PROCESSES)
    print(f"Проміжки: {ranges}")

    # Кожен процес множить числа свого проміжку
    with multiprocessing.Pool(processes=PROCESSES) as pool:
        partial_results = pool.map(multiply_range, ranges)

    # Перемножуємо результати всіх процесів між собою
    result_parallel = 1
    for part in partial_results:
        result_parallel = result_parallel * part

    parallel_time = time.time() - start
    show_number(result_parallel)
    print(f"Час: {parallel_time:.2f} сек")

    # Порівняння
    print()
    print("========== Порівняння ==========")
    print(f"Результати однакові: {result_sequential == result_parallel}")
    print(f"Послідовно:          {sequential_time:.2f} сек")
    print(f"multiprocessing:     {parallel_time:.2f} сек")