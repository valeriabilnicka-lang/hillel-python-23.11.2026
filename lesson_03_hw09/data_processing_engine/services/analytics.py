# Клас SalesAnalytics - поступово накопичує статистику продажів
class SalesAnalytics:

    def __init__(self):
        # Тут зберігаємо тільки підсумки, а не самі замовлення.
        # Тому скільки б рядків не було у файлі, пам'ять не збільшується.
        self.total_sales = 0          # усі валідні продажі (з будь-яким статусом)
        self.completed_sales = 0      # тільки завершені (completed)
        self.total_revenue = 0        # загальна виручка (тільки completed)

        # Словники: ключ - назва товару/категорії, значення - сума
        self.product_quantity = {}    # товар -> скільки одиниць продано
        self.product_revenue = {}     # товар -> виручка
        self.category_revenue = {}    # категорія -> виручка

    def add_sale(self, sale):
        """Додає ОДНЕ замовлення і оновлює статистику."""

        self.total_sales = self.total_sales + 1

        # Виручку і продані одиниці рахуємо тільки для completed.
        # pending і cancelled ще (або вже) не є продажем.
        if sale.status != "completed":
            return

        revenue = sale.get_revenue()

        self.completed_sales = self.completed_sales + 1
        self.total_revenue = self.total_revenue + revenue

        # Кількість проданих одиниць по товару.
        # get(ключ, 0) - повертає поточне значення або 0, якщо ключа ще немає
        self.product_quantity[sale.product] = self.product_quantity.get(sale.product, 0) + sale.quantity

        # Виручка по товару
        self.product_revenue[sale.product] = self.product_revenue.get(sale.product, 0) + revenue

        # Виручка по категорії
        self.category_revenue[sale.category] = self.category_revenue.get(sale.category, 0) + revenue

    def get_average_check(self):
        # Якщо завершених продажів немає - середній чек 0 (ділити на 0 не можна)
        if self.completed_sales == 0:
            return 0
        return self.total_revenue / self.completed_sales

    def get_most_popular_product(self):
        # Шукаємо товар з найбільшою кількістю проданих одиниць
        best_product = "No data"
        best_quantity = 0
        for product, quantity in self.product_quantity.items():
            if quantity > best_quantity:
                best_quantity = quantity
                best_product = product
        return best_product

    def get_highest_revenue_category(self):
        # Шукаємо категорію з найбільшою виручкою
        best_category = "No data"
        best_revenue = 0
        for category, revenue in self.category_revenue.items():
            if revenue > best_revenue:
                best_revenue = revenue
                best_category = category
        return best_category

    def get_top_products(self, count=5):
        # sorted сортує пари (товар, виручка) за виручкою від більшої до меншої.
        # item[1] - це виручка (другий елемент пари).
        # [:count] - беремо тільки перші 5.
        sorted_products = sorted(self.product_revenue.items(),
                                 key=lambda item: item[1],
                                 reverse=True)
        return sorted_products[:count]

    def generate_report(self):
        """Повертає звіт у вигляді одного великого рядка."""
        lines = []
        lines.append("========== SALES ANALYTICS ==========")
        lines.append(f"Total sales: {self.total_sales}")
        lines.append(f"Total revenue: {self.total_revenue:.2f}")
        lines.append(f"Average check: {self.get_average_check():.2f}")
        lines.append("")
        lines.append(f"Most popular product: {self.get_most_popular_product()}")
        lines.append(f"Highest revenue category: {self.get_highest_revenue_category()}")
        lines.append("")
        lines.append("Top 5 products:")

        number = 1
        for product, revenue in self.get_top_products():
            lines.append(f"{number}. {product} - {revenue:.2f}")
            number = number + 1

        lines.append("=====================================")

        # "\n".join(...) склеює всі рядки списку через перенесення рядка
        return "\n".join(lines)
