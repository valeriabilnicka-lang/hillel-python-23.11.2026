# ДЗ 8. Декоратори. Система обробки платежів (патерн Decorator)

from abc import ABC, abstractmethod

# Завдання 1. Абстрактний клас та базовий платіж
# Payment - це "контракт" (інтерфейс). Він каже: кожен платіж і кожен декоратор ЗОБОВ'ЯЗАНІ мати ці 3 методи.. Створити об'єкт самого Payment не можна, бо це абстрактний клас.
class Payment(ABC):

    @abstractmethod
    def get_amount(self):
        pass

    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def process(self):
        pass

# BasicPayment - звичайний платіж без жодних добавок. Це той об'єкт, який ми будемо "обгортати" декораторами.
class BasicPayment(Payment):

    def __init__(self, amount):
        self.amount = amount

    def get_amount(self):
        return self.amount

    def get_description(self):
        return f"Платіж на {self.amount} грн"

    def process(self):
        print("Банк: платіж оброблено")

# Завдання 2. Базовий декоратор
# PaymentDecorator теж є Payment (має ті самі 3 методи),але всередині зберігає ІНШИЙ платіж і просто передає йому всі виклики.
# Сам по собі він нічого не змінює - це "порожня обгортка",від якої будуть успадковуватись конкретні декоратори.
class PaymentDecorator(Payment):

    def __init__(self, payment):
        self._payment = payment  # посилання на платіж, який ми обгортаємо

    def get_amount(self):
        return self._payment.get_amount()

    def get_description(self):
        return self._payment.get_description()

    def process(self):
        self._payment.process()

# Завдання 3. Конкретні декоратори
# комісія 2%
class CommissionDecorator(PaymentDecorator):

    def get_amount(self):
        # Беремо суму "внутрішнього" платежу і додаємо 2%, round(..., 2) - округлюємо до копійок
        return round(self._payment.get_amount() * 1.02, 2)

    def get_description(self):
        return self._payment.get_description() + ", комісія 2%"


# Податок 5%
class TaxDecorator(PaymentDecorator):

    def get_amount(self):
        return round(self._payment.get_amount() * 1.05, 2)

    def get_description(self):
        return self._payment.get_description() + ", податок 5%"


# Страхування +20 грн
class InsuranceDecorator(PaymentDecorator):

    def get_amount(self):
        return self._payment.get_amount() + 20

    def get_description(self):
        return self._payment.get_description() + ", страхування 20 грн"


# Логування
# Суму і опис не змінює (вони беруться з PaymentDecorator),
# а змінює тільки process(): пише в "лог" початок і кінець обробки.
class LoggingDecorator(PaymentDecorator):

    def process(self):
        print(f"[LOG] Початок обробки. Сума: {self.get_amount()} грн")
        self._payment.process()  # передаємо обробку далі всередину
        print(f"[LOG] Обробку завершено")


#Повідомлення
# Теж змінює тільки process(): після обробки "надсилає" повідомлення.
class NotificationDecorator(PaymentDecorator):

    def process(self):
        self._payment.process()  # спочатку обробляємо платіж
        print(f"[SMS] Ваш платіж на суму {self.get_amount()} грн успішно виконано")

# Завдання 4. Перевірка
print("========== 1. Звичайний платіж без декораторів ==========")
payment = BasicPayment(1000)
print("Опис:", payment.get_description())
print("Сума:", payment.get_amount())
payment.process()

print()
print("========== 2. Платіж з усіма декораторами ==========")
# Обгортаємо по черзі: кожен новий декоратор обгортає попередній
payment = BasicPayment(1000)
payment = CommissionDecorator(payment)
payment = TaxDecorator(payment)
payment = InsuranceDecorator(payment)
payment = LoggingDecorator(payment)
payment = NotificationDecorator(payment)

print("Опис:", payment.get_description())
print("Кінцева сума:", payment.get_amount())
print()
payment.process()

print()
print("========== 3. Чи впливає порядок декораторів на суму? ==========")

# Варіант А: комісія -> податок -> страхування
payment_a = InsuranceDecorator(TaxDecorator(CommissionDecorator(BasicPayment(1000))))
print("А:", payment_a.get_description())
print("   Сума:", payment_a.get_amount())
# (1000 * 1.02) * 1.05 + 20 = 1091

# Варіант Б: страхування -> комісія -> податок
payment_b = TaxDecorator(CommissionDecorator(InsuranceDecorator(BasicPayment(1000))))
print("Б:", payment_b.get_description())
print("   Сума:", payment_b.get_amount())
# (1000 + 20) * 1.02 * 1.05 = 1092.42

# Варіант В: податок -> комісія -> страхування
payment_c = InsuranceDecorator(CommissionDecorator(TaxDecorator(BasicPayment(1000))))
print("В:", payment_c.get_description())
print("   Сума:", payment_c.get_amount())
# (1000 * 1.05) * 1.02 + 20 = 1091

print()
print("Висновок:")
print("- А і В дають однакову суму: комісія і податок - це множення,")
print("  а від перестановки множників результат не змінюється.")
print("- Б дає більшу суму: страхування додали ДО відсотків,")
print("  тому комісія і податок нараховуються і на ці 20 грн теж.")

print()
print("========== 4. Порядок впливає і на логування ==========")
# Логування поставили першим (найглибше всередині), тому воно бачить суму ще без комісії, податку і страхування
payment_d = BasicPayment(1000)
payment_d = LoggingDecorator(payment_d)
payment_d = CommissionDecorator(payment_d)
payment_d = TaxDecorator(payment_d)
payment_d = InsuranceDecorator(payment_d)
payment_d = NotificationDecorator(payment_d)

print("Кінцева сума:", payment_d.get_amount())
payment_d.process()
print("-> У лозі записано 1000 грн, хоча клієнт заплатив", payment_d.get_amount(), "грн.")
print("   Тому логування краще ставити після всіх декораторів, що змінюють суму.")
