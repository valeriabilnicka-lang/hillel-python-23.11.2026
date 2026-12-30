# ДЗ 18. Flask-додаток «ТурЛенд»

from flask import Flask, render_template, request

app = Flask(__name__)


# Список турів. Бази даних поки немає, тому зберігаємо дані
# просто як список словників.
tours = [
    {
        "title": "Кавові традиції Львова",
        "city": "Львів",
        "description": "Прогулянка старим містом з дегустацією кави у трьох легендарних кав'ярнях.",
        "price": 650,
        "date": "2027-01-16",
    },
    {
        "title": "Майстер-клас з гончарства",
        "city": "Київ",
        "description": "Створіть власну чашку на гончарному крузі під керівництвом майстра.",
        "price": 900,
        "date": "2027-01-23",
    },
    {
        "title": "Підземна Одеса",
        "city": "Одеса",
        "description": "Екскурсія катакомбами з ліхтариками та історіями про контрабандистів.",
        "price": 750,
        "date": "2027-02-06",
    },
    {
        "title": "Зимовий похід до водоспаду Пробій",
        "city": "Яремче",
        "description": "Легкий маршрут Карпатами, гаряча юшка біля вогнища і краєвиди гір.",
        "price": 1200,
        "date": "2027-02-13",
    },
    {
        "title": "Готична архітектура Чернівців",
        "city": "Чернівці",
        "description": "Огляд резиденції митрополитів (ЮНЕСКО) та старовинних вулиць міста.",
        "price": 550,
        "date": "2027-02-20",
    },
]


# ---------- Головна сторінка ----------
@app.route("/")
def index():
    return render_template("index.html")


# ---------- Сторінка турів ----------
@app.route("/tours")
def tours_page():
    # Передаємо список турів у шаблон під назвою tours
    return render_template("tours.html", tours=tours)


# ---------- Сторінка бронювання ----------
# methods=["GET", "POST"]:
#   GET  - користувач просто відкрив сторінку -> показуємо форму
#   POST - користувач натиснув "Надіслати заявку" -> обробляємо дані
@app.route("/booking", methods=["GET", "POST"])
def booking():
    if request.method == "POST":
        # Беремо дані з форми за значенням атрибута name у HTML
        name = request.form.get("name")
        email = request.form.get("email")
        tour = request.form.get("tour")
        people = request.form.get("people")

        # Показуємо ту саму сторінку, але вже з підтвердженням
        return render_template("booking.html", tours=tours, success=True,
                               name=name, email=email, tour=tour, people=people)

    # GET-запит: показуємо порожню форму
    return render_template("booking.html", tours=tours, success=False)


# ---------- Додатковий маршрут: Про нас ----------
@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    # debug=True - сервер сам перезапускається після змін у коді
    # і показує детальні помилки в браузері
    app.run(debug=True)
