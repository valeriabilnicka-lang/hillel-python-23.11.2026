# ДЗ 17. Асинхронні черги

import asyncio
import random
import time


TASKS_COUNT = 10       # скільки всього завдань створить producer
CONSUMERS_COUNT = 3    # скільки споживачів (consumer) працюють одночасно

start_time = time.time()

# Допоміжна функція: скільки секунд минуло від старту програми
def elapsed():
    return f"[{time.time() - start_time:5.1f} сек]"

# Виробник (producer)
# Кожну секунду кладе в чергу одне нове завдання.
async def producer(queue):
    for i in range(1, TASKS_COUNT + 1):
        await asyncio.sleep(1)  # затримка 1 секунда перед кожним завданням

        task = f"Завдання {i}"

        # put() кладе завдання в чергу.
        # Якщо в черзі вже 5 завдань (maxsize=5), put() буде ЧЕКАТИ,
        # поки якийсь consumer не забере завдання і не звільнить місце.
        await queue.put(task)
        print(f"{elapsed()} Producer: додав '{task}'. У черзі: {queue.qsize()}")

    # Коли всі завдання додано - кладемо в чергу по одному None
    # для кожного споживача. None - це сигнал роботи більше немає, завершуйся.
    for _ in range(CONSUMERS_COUNT):
        await queue.put(None)

    print(f"{elapsed()} Producer: усі завдання додано")


# Споживач (consumer)
# Постійно забирає завдання з черги і виконує їх.
# name - ім'я споживача, щоб у консолі було видно, хто що робить.
async def consumer(queue, name):
    while True:
        # get() забирає завдання з черги.
        # Якщо черга порожня - consumer чекає, поки producer щось додасть.
        task = await queue.get()

        # Отримали сигнал завершення - виходимо з циклу
        if task is None:
            queue.task_done()
            print(f"{elapsed()} {name}: завершив роботу")
            break

        print(f"{elapsed()} {name}: взяв '{task}' в роботу")

        # Імітуємо роботу над завданням: 2-3 секунди
        work_time = round(random.uniform(2, 3), 1)
        await asyncio.sleep(work_time)

        print(f"{elapsed()} {name}: виконав '{task}' за {work_time} сек")

        # task_done() повідомляє черзі, що завдання оброблено
        queue.task_done()


#Головна функція
async def main():
    # Черга, в якій одночасно може бути максимум 5 завдань
    queue = asyncio.Queue(maxsize=5)

    # Створюємо список споживачів: Consumer-1, Consumer-2, Consumer-3
    consumers = []
    for i in range(1, CONSUMERS_COUNT + 1):
        consumers.append(consumer(queue, f"Consumer-{i}"))

    # Запускаємо producer і всіх consumer одночасно.
    # *consumers розпаковує список у окремі аргументи.
    await asyncio.gather(producer(queue), *consumers)

    print(f"{elapsed()} Усі завдання оброблено")


if __name__ == "__main__":
    asyncio.run(main())