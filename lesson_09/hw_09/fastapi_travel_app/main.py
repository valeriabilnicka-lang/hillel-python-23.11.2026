# ДЗ 19. FastAPI-додаток «ТурЛенд»
# Запуск: uvicorn main:app --reload
# Потім відкрити: http://127.0.0.1:8000/

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse

from templates import templates   # наш об'єкт Jinja2Templates з templates.py

app = FastAPI(title="ТурЛенд")


# Список турів. Бази даних немає, тому дані зберігаємо як список словників.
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
        "title": "Сапборд по Дніпру",
        "city": "Дніпро",
        "description": "Активний відпочинок на воді з інструктором, підходить для новачків.",
        "price": 800,
        "date": "2027-05-15",
    },
    {
        "title": "Похід до водоспаду Пробій",
        "city": "Яремче",
        "description": "Легкий маршрут Карпатами, юшка біля вогнища і краєвиди гір.",
        "price": 1200,
        "date": "2027-02-13",
    },
    {
        "title": "Готичні Чернівці",
        "city": "Чернівці",
        "description": "Огляд резиденції митрополитів (ЮНЕСКО) та старовинних вулиць міста.",
        "price": 550,
        "date": "2027-02-20",
    },
]


# ---------- Головна сторінка ----------
# response_class=HTMLResponse - підказка для /docs, що повертається HTML, а не JSON.
# request: Request - FastAPI сам передає сюди об'єкт запиту;
# Jinja2Templates обов'язково потребує його для побудови сторінки.
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")


# ---------- Сторінка турів ----------
@app.get("/tours", response_class=HTMLResponse)
async def tours_page(request: Request):
    # context - словник зі змінними, які будуть доступні в шаблоні
    return templates.TemplateResponse(
        request=request,
        name="tours.html",
        context={"tours": tours},
    )


# ---------- Бронювання: показати форму (GET) ----------
@app.get("/booking", response_class=HTMLResponse)
async def booking_form(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="booking.html",
        context={"tours": tours, "success": False},
    )


# ---------- Бронювання: прийняти форму (POST) ----------
# Form(...) каже FastAPI: взяти значення з поля HTML-форми з такою самою назвою.
# Три крапки (...) означають, що поле обов'язкове.
# Тип int для people FastAPI перевірить сам: якщо прийде не число - буде помилка 422.
# Для роботи Form потрібна бібліотека python-multipart.
@app.post("/booking", response_class=HTMLResponse)
async def booking_submit(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    tour: str = Form(...),
    people: int = Form(..., ge=1, le=20),   # ge - не менше 1, le - не більше 20
):
    return templates.TemplateResponse(
        request=request,
        name="booking.html",
        context={
            "tours": tours,
            "success": True,
            "name": name,
            "email": email,
            "tour": tour,
            "people": people,
        },
    )


# ---------- Про нас ----------
@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    return templates.TemplateResponse(request=request, name="about.html")


# Дозволяє запускати також кнопкою Run у PyCharm (python main.py).
# Основний спосіб запуску за завданням - команда uvicorn main:app --reload
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)
