# ДЗ 15. Основи асинхронності

import asyncio
import random
import time


# Асинхронна функція, яка завантажує одну сторінку.
# Справжнього завантаження немає, його симулюємо через asyncio.sleep().
async def download_page(url: str):
    # Випадковий час від 1 до 5 секунд, округлений до сотих
    delay = round(random.uniform(1, 5), 2)

    print(f"Почали завантаження: {url}")

    # await asyncio.sleep() - пауза, яка не блокує програму.
    # Поки ця сторінка завантажується, Python виконує інші корутини.
    # (time.sleep() тут використовувати не можна,він зупинив би все.)
    await asyncio.sleep(delay)

    print(f"Завантажено: {url} за {delay} сек")

# Головна асинхронна функція: завантажує всі сторінки одночасно
async def main(urls: list):
    # Створюємо список корутин по одній на кожен URL.
    # тут функції ще не виконуються, ми лише готуємо завдання.
    tasks = []
    for url in urls:
        tasks.append(download_page(url))

    # asyncio.gather запускає всі корутини одночасно і чекає, поки завершаться всі.
    # Зірочка * розпаковує список: gather(tasks[0], tasks[1], ...)
    await asyncio.gather(*tasks)


if __name__ == "__main__":
    urls = [
        "https://example.com",
        "https://python.org",
        "https://github.com",
        "https://pypi.org",
        "https://docs.python.org",
        "https://stackoverflow.com",
        "https://wikipedia.org",
    ]

    start = time.time()

    # asyncio.run запускає цикл подій (event loop) і нашу головну корутину
    asyncio.run(main(urls))

    total_time = time.time() - start
    print()
    print(f"Усі {len(urls)} сторінок завантажено за {total_time:.2f} сек")
    print("Загальний час дорівнює часу найдовшого завантаження,")
    print("а не сумі всіх, бо сторінки завантажувались одночасно.")