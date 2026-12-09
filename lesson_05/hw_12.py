# ДЗ 12. Сума парних позитивних чисел у великому масиві
# Два варіанти: послідовний і з кількома процесами (multiprocessing),з вимірюванням часу виконання.
import multiprocessing
import random
import time

# Кількість чисел у масиві
SIZE = 10_000_000
# Кількість процесів = кількість ядер процесора
PROCESSES = multiprocessing.cpu_count()

# Функція рахує суму парних позитивних чисел у списку.Її використовуємо для 2х варінаів.
def sum_even_positive(numbers):
    total = 0
    for number in numbers:
        # > 0 - позитивне, % 2 == 0 - парне
        if number > 0 and number % 2 == 0:
            total = total + number
    return total


# Функція ділить великий список на parts приблизно рівних частин
def split_into_parts(numbers, parts):
    part_size = len(numbers) // parts   # // - ціле ділення
    chunks = []
    for i in range(parts):
        start = i * part_size
        # Остання частина забирає все, що залишилось до кінця списку
        if i == parts - 1:
            end = len(numbers)
        else:
            end = start + part_size
        chunks.append(numbers[start:end])
    return chunks
if __name__ == "__main__":

    #Створюємо масив випадкових чисел
    print(f"Створюємо список із {SIZE} випадкових чисел від -100 до 1000...")
    numbers = []
    for _ in range(SIZE):
        numbers.append(random.randint(-100, 1000))
    print("Список створено")
    print(f"Кількість ядер процесора: {PROCESSES}")

    # Варіант 1. Послідовн
    print()
    print("========== Послідовний варіант ==========")
    start = time.time()
    result_sequential = sum_even_positive(numbers)
    sequential_time = time.time() - start
    print(f"Результат: {result_sequential}")
    print(f"Час: {sequential_time:.2f} сек")

    # Варіант 2. Кілька процесів
    print()
    print("========== Варіант з multiprocessing ==========")
    start = time.time()

    # Ділимо список на стільки частин, скільки в нас процесів
    chunks = split_into_parts(numbers, PROCESSES)

    # Pool - басейн процесів. map() роздає кожну частину окремому процесу, кожен процес рахує свою суму, а map() повертає список цих сум.
    with multiprocessing.Pool(processes=PROCESSES) as pool:
        partial_sums = pool.map(sum_even_positive, chunks)

    # Складаємо суми всіх частин
    result_parallel = sum(partial_sums)

    parallel_time = time.time() - start
    print(f"Суми окремих частин: {partial_sums}")
    print(f"Результат: {result_parallel}")
    print(f"Час: {parallel_time:.2f} сек")

    # Порівняння
    print()
    print("========== Порівняння ==========")
    print(f"Результати однакові: {result_sequential == result_parallel}")
    print(f"Послідовно:          {sequential_time:.2f} сек")
    print(f"multiprocessing:     {parallel_time:.2f} сек")