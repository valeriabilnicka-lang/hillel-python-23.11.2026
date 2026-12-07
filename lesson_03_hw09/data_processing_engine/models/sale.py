# Клас Sale - одне замовлення (один рядок з CSV)

class Sale:

    # Атрибути класу - спільні для всіх об'єктів Sale.Це наші лічильники.
    total_attempts = 0   # скільки разів пробували створити замовлення
    created_count = 0    # скільки замовлень створено успішно

    # Допустимі статуси та обов'язкові поля
    allowed_statuses = ["completed", "cancelled", "pending"]
    required_fields = ["id", "product", "category", "quantity", "price", "status"]

    def __init__(self, row):
 # row - це словник з одним рядком CSV

        # Кожен виклик конструктора - це нова спроба, тому одразу +1
        Sale.total_attempts = Sale.total_attempts + 1

        # 1. Перевіряємо, що всі поля існують
        for field in Sale.required_fields:
            value = row.get(field)  # get поверне None, якщо поля немає
            if value is None or value.strip() == "":
                # raise зупиняє конструктор, тому об'єкт НЕ створюється
                raise ValueError(f"поле '{field}' відсутнє або порожнє")

        # 2. id - ціле число
        try:
            sale_id = int(row["id"])
        except ValueError:
            raise ValueError(f"id '{row['id']}' не є цілим числом")

        #  3. Кількість - ціле число більше 0
        try:
            quantity = int(row["quantity"])
        except ValueError:
            raise ValueError(f"кількість '{row['quantity']}' не є цілим числом")
        if quantity <= 0:
            raise ValueError(f"кількість має бути більшою за 0, а отримали {quantity}")

        #  4. Ціна - число більше 0
        try:
            price = float(row["price"])
        except ValueError:
            raise ValueError(f"ціна '{row['price']}' не є числом")
        if price <= 0:
            raise ValueError(f"ціна має бути більшою за 0, а отримали {price}")

        # 5. Статус - один із допустимих
        status = row["status"].strip()
        if status not in Sale.allowed_statuses:
            raise ValueError(f"недопустимий статус '{status}'")

        # Якщо дійшли сюди - усі перевірки пройдені, зберігаємо дані
        self.id = sale_id
        self.product = row["product"].strip()
        self.category = row["category"].strip()
        self.quantity = quantity
        self.price = price
        self.status = status

        # Об'єкт створено успішно
        Sale.created_count = Sale.created_count + 1

    # Виручка одного замовлення
    def get_revenue(self):
        return self.quantity * self.price

    def __str__(self):
        return (f"Sale #{self.id}: {self.product} ({self.category}), "
                f"{self.quantity} x {self.price}, {self.status}")
