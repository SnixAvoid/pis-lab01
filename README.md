# ПИС — ЛР №1

Джума Даниэль Анасович, БСТ2355.


Консольные программы: `python helloworld.py` и `python mygroup.py`.
Для порога 4.5 останутся три учебные записи. Имена демонстрационные.

В админке создайте три записи. У первой включите права персонала и суперпользователя,
у второй оставьте обычные права, у третьей отключите статус «Активный».

## Как запустить

Python 3.12 и Django 5.2. Создайте окружение: `python -m venv .venv`.
Активируйте его с помощью `.venv\Scripts\activate.bat` в cmd,
`.venv\Scripts\Activate.ps1` в PowerShell или `source .venv/bin/activate` в Linux.

```text
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Откройте http://127.0.0.1:8000/. Для входа в /admin/ создайте
суперпользователя командой `python manage.py createsuperuser`.
SQLite создаётся локально при миграции.
