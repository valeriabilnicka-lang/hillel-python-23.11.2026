# ДЗ 11. Завантаження файлів із мережі
# Два варіанти: послідовний і багатопотоковий, з вимірюванням часу.
import threading
import time
import urllib.request

# Список сторінок, які буду грузити
URLS = [
    "https://example.com",
    "https://www.python.org",
    "https://docs.python.org/3/",
    "https://pypi.org",
    "https://github.com",
]

# Функція завантажує 1 сторінку і виводить, скільки байт отримали
def download(url):
    start = time.time()
    try:
        # urlopen відкриває сторінку, read() читає весь її вміст (у байтах)
        response = urllib.request.urlopen(url, timeout=15)
        content = response.read()
        end = time.time()
        print(f"{url} - завантажено {len(content)} байт за {end - start:.2f} сек")
    except Exception as error:
        # Якщо сайт не відповів або немає інтернету - не падає, а пише помилку
        print(f"{url} - помилка: {error}")

# Варіант 1. Послідовне завантаження
# Сторінки завантажуються по черзі: наступна починається тільки після того, як закінчилась попередня.
def download_sequential():
    for url in URLS:
        download(url)


# Варіант 2. Багатопотокове завантаження
# Для кожної сторінки створюємо окремий потік.Поки один потік чекає відповіді від сервера, інші теж працюють,тому всі сторінки завантажуються майже одночасно.
def download_with_threads():
    threads = []

    # Створюємо і запускаємо потоки
    for url in URLS:
        # target - яку функцію виконати, args - з якими аргументами
        # (url,) - кортеж з одного елемента, тому кома в кінці обов'язкова
        thread = threading.Thread(target=download, args=(url,))
        threads.append(thread)
        thread.start()
    # Чекаємо, поки всі потоки закінчать роботу
    for thread in threads:
        thread.join()


if __name__ == "__main__":
    print("========== Послідовне завантаження ==========")
    start = time.time()
    download_sequential()
    sequential_time = time.time() - start
    print(f"Загальний час: {sequential_time:.2f} сек")

    print()
    print("========== Багатопотокове завантаження ==========")
    start = time.time()
    download_with_threads()
    threads_time = time.time() - start
    print(f"Загальний час: {threads_time:.2f} сек")

    print()
    print("========== Порівняння ==========")
    print(f"Послідовно:     {sequential_time:.2f} сек")
    print(f"З потоками:     {threads_time:.2f} сек")
    if threads_time > 0:
        print(f"Потоки швидші у {sequential_time / threads_time:.1f} раза")