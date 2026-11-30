# ДЗ 6. Система управління товарами
class Product:
    # Атрибут класу - спільний для всіх товарів.
    allowed_categories = ["Electronics", "Clothing", "Food", "Books", "Home"]

    def __init__(self, name, price, quantity, category):
        # Тут пишемо self.name, а не self._name, так автоматично викличе setter і всі перевірки спрацюють вже при створенні товару.
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    # PROPERTY: name
    # @property - це "getter": спрацьовує, коли читаємо product.name
    @property
    def name(self):
        return self._name

    # @name.setter - спрацьовує, коли записуємо product.name = ...
    @name.setter
    def name(self, value):
        # strip() прибирає пробіли по краях,щоб назва з самих пробілів "   " теж вважалась порожньою
        if value.strip() == "":
            raise ValueError("Назва товару не може бути порожньою")
        self._name = value

    # PROPERTY: price
    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self._price = value

    # PROPERTY: quantity
    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("Кількість не може бути від'ємною")
        self._quantity = value

    # PROPERTY: category
    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        # Категорія має бути зі списку дозволених
        if value not in Product.allowed_categories:
            raise ValueError(f"Категорія '{value}' не дозволена. "
                             f"Дозволені: {Product.allowed_categories}")
        self._category = value

    # Методи
    # 1. Збільшення запасів
    def increase_stock(self, amount):
        if amount <= 0:
            raise ValueError("Кількість для додавання має бути більшою за 0")
        self.quantity = self.quantity + amount
        print(f"Запас товару {self.name} збільшено на {amount}. Тепер: {self.quantity}")

    # 2. Зменшення запасів
    def decrease_stock(self, amount):
        if amount <= 0:
            raise ValueError("Кількість для списання має бути більшою за 0")
        if amount > self.quantity:
            raise ValueError(f"Неможливо списати {amount} шт., на складі лише {self.quantity}")
        self.quantity = self.quantity - amount
        print(f"Запас товару {self.name} зменшено на {amount}. Тепер: {self.quantity}")

    # 3. Загальна вартість товару на складі = ціна * кількість
    def calculate_total_value(self):
        return self.price * self.quantity

    # Магічні методи
    # print(product) ->текст про товар
    def __str__(self):
        return (f"Товар: {self.name} | категорія: {self.category} | "
                f"ціна: {self.price} | кількість: {self.quantity}")

    # product1 == product2 -> однакові, якщо збігаються назва І категорія
    def __eq__(self, other):
        return self.name == other.name and self.category == other.category

    # product1 < product2 -> порівнюємо за ціною
    def __lt__(self, other):
        return self.price < other.price

    # product1 + product2 -> додаємо кількість другого товару до першого.
    # Змінюємо епрший об'єкт (self) і повертаємо його ж, новий не створюємо.
    def __add__(self, other):
        # Сумісні товари - це товари з однаковою назвою та категорією. self == other тут викликає наш __eq__
        if not self == other:
            raise ValueError(f"Не можна об'єднати різні товари: {self.name} і {other.name}")
        self.quantity = self.quantity + other.quantity
        return self

    # product1 * 3 -> множимо кількість на число.
    # Теж змінюємо сам об'єкт і повертаємо його.
    def __mul__(self, number):
        # Якщо number від'ємне, setter quantity видасть помилку
        self.quantity = self.quantity * number
        return self

# Перевіра

product1 = Product("Keyboard", 1500, 10, "Electronics")
product2 = Product("Keyboard", 1500, 5, "Electronics")
product3 = Product("Mouse", 700, 20, "Electronics")

print("----- Товари -----")
print(product1)
print(product2)
print(product3)

print()
print("----- Порівняння -----")
print("product1 == product2:", product1 == product2)  # True: назва і категорія однакові
print("product1 == product3:", product1 == product3)  # False: різні назви
print("product1 < product2:", product1 < product2)    # False: ціни однакові
print("product3 < product1:", product3 < product1)    # True: 700 < 1500

print()
print("----- Методи -----")
product3.increase_stock(5)
product3.decrease_stock(10)
print("Загальна вартість product1:", product1.calculate_total_value())

print()
print("----- Об'єднання кількості (+) -----")
result = product1 + product2
print(result)
print("product1 змінився:", product1)
print("result і product1 - це один і той самий об'єкт:", result is product1)

print()
print("----- Множення кількості (*) -----")
result = product1 * 3
print(result)

print()
print("----- Заборонені дії -----")
# try / except: спробуй виконати, а якщо буде помилка, то виведи її текст.

try:
    Product("", 100, 1, "Books")
except ValueError as error:
    print("Помилка:", error)

try:
    Product("Book", -100, 1, "Books")
except ValueError as error:
    print("Помилка:", error)

try:
    Product("Book", 100, -1, "Books")
except ValueError as error:
    print("Помилка:", error)

try:
    Product("Book", 100, 1, "Cars")
except ValueError as error:
    print("Помилка:", error)

try:
    product1.price = -50
except ValueError as error:
    print("Помилка:", error)

try:
    product3.decrease_stock(1000)
except ValueError as error:
    print("Помилка:", error)

try:
    product1 + product3
except ValueError as error:
    print("Помилка:", error)
