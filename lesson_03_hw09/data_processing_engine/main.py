# ДЗ 9. Data Processing Engine
# файл читає продажі, рахує статистику і зберігає звіт.
import os

from generators.sales_generator import read_sales
from models.sale import Sale
from services.analytics import SalesAnalytics
INPUT_FILE = "data/sales.csv"
REPORT_FILE = "reports/sales_report.txt"

def main():
# 1. Створюємо об'єкт аналітики
    analytics = SalesAnalytics()

    chunk_number = 0
 # 2. Читаємо файл блоками по 20 рядків.
 # На кожному кроці циклу chunk - це список з НЕ більше ніж 20 рядків.
    for chunk in read_sales(INPUT_FILE, 20):
        chunk_number = chunk_number + 1
        print(f"Блок №{chunk_number}: прочитано рядків - {len(chunk)}")

# 3. Для кожного рядка пробуємо створити об'єкт Sale
        for row in chunk:
            try:
                sale = Sale(row)
            except ValueError as error:
# Дані некоректні - об'єкт не створено, просто пропускаємо рядок
                print(f"   Пропущено рядок {row}: {error}")
                continue  # переходимо до наступного рядка

# 4. Передаємо валідне замовлення в аналітику (по одному)
            analytics.add_sale(sale)

# Після цього блоку змінна chunk на наступному кроці циклу,буде замінена новим блоком, а старі рядки і замовлення, більше ніде не зберігаються. Тому в пам'яті завжди <= 20 рядків.

# 5. Виводимо лічильники з класу Sale
    print()
    print(f"Спроб створити замовлення: {Sale.total_attempts}")
    print(f"Успішно створено замовлень: {Sale.created_count}")
    print(f"Пропущено некоректних рядків: {Sale.total_attempts - Sale.created_count}")

# 6. Формуємо звіт
    report = analytics.generate_report()
    print()
    print(report)

    # 7. Зберігаємо звіт у файл.
    # os.makedirs створює папку reports, якщо її ще немає.
    # exist_ok=True - не видавати помилку, якщо папка вже є.
    os.makedirs("reports", exist_ok=True)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write(report)

    print()
    print(f"Звіт збережено у файл: {REPORT_FILE}")


# Запускаємо main() тільки якщо цей файл запущено напряму
if __name__ == "__main__":
    main()
