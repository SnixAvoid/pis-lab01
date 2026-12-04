# Лабораторная работа №1

В mygroup.py вводится порог среднего балла. В админке Django проверил обычного пользователя, суперпользователя и отключённую учётную запись.

## Запуск

```
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Откройте http://127.0.0.1:8000/.

Консольные программы запускаются отдельно.

```
python helloworld.py
python mygroup.py
```
