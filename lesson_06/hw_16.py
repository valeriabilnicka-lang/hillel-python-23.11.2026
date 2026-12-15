# ДЗ 16. Робота з асинхронними HTTP-запитами

import asyncio
import time

import aiohttp   # встановила: pip install aiohttp

# Виконує HTTP-запит до одного URL і повертає статус сторінки (200, 404 і т.д.).
# Якщо підключитися не вдалося - повертає текст помилки.
async def fetch_content(url: str):
    try:
        # Максимальний час очікування відповіді - 15 секунд
        timeout = aiohttp.ClientTimeout(total=15)

        # ClientSession - браузер, через який робимо запити.
        # async with - після завершення блоку сесія сама закриється.
        async with aiohttp.ClientSession(timeout=timeout) as session:

            # session.get(url) - відправляємо GET-запит
            async with session.get(url) as resp:

                # Чекаємо, поки завантажиться вміст сторінки
                await resp.text()

                # Повертаємо статус відповіді
                return resp.status

    # Сервер не відповів вчасно
    except asyncio.TimeoutError:
        return "Помилка: час очікування вичерпано"

    # Інші проблеми з підключенням: немає інтернету, неправильна адреса,сервер недоступний, проблема з SSL-сертифікатом тощо
    except aiohttp.ClientError as error:
        return f"Помилка підключення: {error}"

# Завантажує всі URL одночасно і друкує результат для кожного
async def fetch_all(urls: list):
    start = time.time()

    # Готуємо корутину для кожного URL
    tasks = []
    for url in urls:
        tasks.append(fetch_content(url))

    # Запускаємо всі запити одночасно і чекаємо, поки завершаться всі.
    # gather повертає список результатів У ТОМУ Ж ПОРЯДКУ, що й список urls.
    results = await asyncio.gather(*tasks)

    # zip з'єднує два списки попарно: (url1, status1), (url2, status2), ...
    for url, status in zip(urls, results):
        print(f"URL: {url}, Status: {status}")

    print()
    print(f"Усі запити виконано за {time.time() - start:.2f} сек")

if __name__ == "__main__":
    asyncio.run(fetch_all([
        "https://httpbin.org/delay/3",
        "https://httpbin.org/delay/2",
        "https://httpbin.org/delay/4",
        "https://httpbin.org/wrong/",
        "https://httpbin.org/delay/1",
        "https://hard.rozetka.com.ua/ua/videocards/c80087/"
    ]))