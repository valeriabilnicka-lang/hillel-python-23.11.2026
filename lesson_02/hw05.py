# ДЗ 5. Система банківських рахунків

# 1. Базовий клас BankAccount
class BankAccount:

    # __init__ - конструктор,викликається автоматично,коли ми створюємо новий рахунок, наприклад:
    # acc1 = BankAccount("Валерія", "UA001", 1000)
    def __init__(self, owner, account_number, balance): # Підкреслення _ на початку означає, що атрибут "внутрішній",працюємо з балансом тільки через методи класу.
        self.owner = owner                    # власник рахунку
        self.account_number = account_number  # номер рахунку
        self._balance = balance

    # Метод для отримання поточного балансу
    def get_balance(self):
        return self._balance

    # Метод для поповнення рахунку
    def deposit(self, amount):
        # Перевірка: не можна поповнити на 0 або від'ємну суму
        if amount <= 0:
            print(f"Помилка: не можна поповнити рахунок {self.account_number} на суму {amount}")
            return False

        # Якщо сума нормальна - додаємо її до балансу
        self._balance = self._balance + amount
        print(f"Рахунок {self.account_number} поповнено на {amount}. Баланс: {self._balance}")
        return True

    # Метод для зняття коштів
    def withdraw(self, amount):
        # Перевірка 1: сума має бути більшою за 0
        if amount <= 0:
            print(f"Помилка: сума зняття має бути більшою за 0")
            return False

        # Перевірка 2: не можна зняти більше, ніж є на рахунку
        if amount > self._balance:
            print(f"Помилка: на рахунку {self.account_number} недостатньо коштів. "
                  f"Баланс: {self._balance}, спроба зняти: {amount}")
            return False

        # Якщо все добре - віднімаємо суму від балансу
        self._balance = self._balance - amount
        print(f"З рахунку {self.account_number} знято {amount}. Баланс: {self._balance}")
        return True

    # Метод для переказу коштів на інший рахунок
    def transfer(self, other_account, amount):
        # Перевірка: не можна переказати гроші самому собі
        if self.account_number == other_account.account_number:
            print("Помилка: не можна переказати кошти на той самий рахунок")
            return False

        print(f"Переказ {amount} з рахунку {self.account_number} на рахунок {other_account.account_number}")

        # Спочатку пробуємо зняти гроші з нашого рахунку, withdraw() поверне True, якщо зняття пройшло успішно.
        if self.withdraw(amount):
            # Якщо зняли - зараховуємо гроші на інший рахунок
            other_account.deposit(amount)
            return True
        else:
            print("Переказ не виконано")
            return False

    # Магічні методи

    # __str__ викликається автоматично, коли ми пишемо print(рахунок)
    def __str__(self):
        return f"Рахунок {self.account_number}, власник: {self.owner}, баланс: {self._balance}"

    # __eq__ викликається, коли ми пишемо рахунок1 == рахунок2, рахунки вважаються однаковими, якщо в них однаковий номер
    def __eq__(self, other):
        return self.account_number == other.account_number

    # __lt__ викликається, коли ми пишемо рахунок1 < рахунок2, (lt = less than = "менше ніж"). Порівнюємо за балансом.
    def __lt__(self, other):
        return self._balance < other._balance


# 2. Накописувальний рахунок,дочірній клас
# У дужках вказуємо BankAccount - це означає, що SavingsAccount, успадковує всі атрибути та методи BankAccount, (deposit, withdraw, transfer, get_balance, __str__ і т.д.)
class SavingsAccount(BankAccount):

    def __init__(self, owner, account_number, balance, interest_rate):
        # super().__init__ викликає конструктор батьківського класу, щоб не писати ще раз self.owner = ..., self.account_number = ...
        super().__init__(owner, account_number, balance)
        # Додаємо новий атрибут, якого немає у BankAccount
        self.interest_rate = interest_rate  # ставка у відсотках, наприклад 5 = 5%

    # Метод для нарахування відсотків
    def add_interest(self):
        interest = self._balance * self.interest_rate / 100
        self._balance = self._balance + interest
        print(f"На рахунок {self.account_number} нараховано відсотки: {interest}. "
              f"Баланс: {self._balance}")

    # Перевизначаємо __str__, щоб показати ще й ставку
    def __str__(self):
        return (f"Накопичувальний рахунок {self.account_number}, власник: {self.owner}, "
                f"баланс: {self._balance}, ставка: {self.interest_rate}%")


# 3. Бізнес рахунок, дочірній клас
class BusinessAccount(BankAccount):

    def __init__(self, owner, account_number, balance, credit_limit):
        super().__init__(owner, account_number, balance)
        self.credit_limit = credit_limit  # на скільки коштів можна піти в мінус

    # Перевизначаємо метод withdraw, у обичному рахунку не можна зняти більше, ніж є на балансі, тут можна, але тільки в межах кредитного ліміту.
    def withdraw(self, amount):
        if amount <= 0:
            print(f"Помилка: сума зняття має бути більшою за 0")
            return False

        # Скільки всього грошей доступно: свої + кредитні
        available = self._balance + self.credit_limit

        if amount > available:
            print(f"Помилка: на рахунку {self.account_number} перевищено кредитний ліміт. "
                  f"Доступно: {available}, спроба зняти: {amount}")
            return False

        self._balance = self._balance - amount
        print(f"З рахунку {self.account_number} знято {amount}. Баланс: {self._balance}")
        return True

    # Метод для платежу. Всередині використовуємо withdraw, бо логіка перевірки та сама.
    def pay(self, amount, recipient):
        print(f"Платіж {amount} з рахунку {self.account_number} на користь: {recipient}")
        return self.withdraw(amount)

    def __str__(self):
        return (f"Бізнес-рахунок {self.account_number}, власник: {self.owner}, "
                f"баланс: {self._balance}, кредитний ліміт: {self.credit_limit}")


# 4. Перевірка
# Створюємо рахунки
account1 = BankAccount("Валерія", "UA001", 1000)
account2 = BankAccount("Катерина", "UA002", 500)
savings = SavingsAccount("Вячеслав", "UA003", 10000, 5)
business = BusinessAccount("Андрій", "UA004", 2000, 5000)

print("----- Усі рахунки -----")
print(account1)
print(account2)
print(savings)
print(business)

print()
print("----- Поповнення -----")
account1.deposit(300)

print()
print("----- Зняття -----")
account2.withdraw(200)

print()
print("----- Переказ -----")
account1.transfer(account2, 400)

print()
print("----- Отримання балансу -----")
print("Баланс account1:", account1.get_balance())
print("Баланс account2:", account2.get_balance())

print()
print("----- Нарахування відсотків -----")
savings.add_interest()

print()
print("----- Платіж з бізнес-рахунку (у межах кредитного ліміту) -----")
# На балансі 2000, ліміт 5000, тобто можна витратити до 7000
business.pay(6000, "Постачальник")

print()
print("----- Порівняння рахунків -----")
print("account1 == account2:", account1 == account2)
account_copy = BankAccount("Хтось інший", "UA001", 0)
print("account1 == рахунок з тим самим номером UA001:", account1 == account_copy)
print("account1 < savings:", account1 < savings)
print("savings < account2:", savings < account2)

print()
print("----- Заборонені дії -----")
account1.deposit(-50)            # від'ємне поповнення
account1.deposit(0)              # нульове поповнення
account2.withdraw(100000)        # зняти більше, ніж є на рахунку
account1.transfer(account1, 100) # переказ на той самий рахунок
business.pay(5000, "Оренда")     # перевищення кредитного ліміту

print()
print("----- Підсумок -----")
print(account1)
print(account2)
print(savings)
print(business)
