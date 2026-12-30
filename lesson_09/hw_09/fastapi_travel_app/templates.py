# Налаштування шаблонів Jinja2.
# Винесено в окремий файл, щоб main.py залишався коротшим
# і щоб шаблони можна було підключати з різних файлів проєкту.

import os

from fastapi.templating import Jinja2Templates

# Повний шлях до папки templates поруч із цим файлом.
# Так шаблони знайдуться, з якої б папки не запускали сервер.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))
