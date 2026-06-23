# Решение билета 9

## Тема
Meta-теги в Django-приложении.

## Что исправлено

- Добавлены обязательные meta-теги: `description`, `keywords`, `author`, `robots`, `viewport`.
- Добавлена canonical-ссылка.
- Добавлены Open Graph meta-теги для корректного отображения страницы при публикации ссылки.
- Добавлены Twitter Card meta-теги.
- Удалены лишние импорты и view-заглушки из `main/views.py`.
- Исправлена структура маршрутов: главный маршрут вынесен в `main/urls.py`, а проектный `urls.py` подключает приложение через `include`.
- Убрано ненужное обращение к модели `Item` на главной странице, потому что задание билета связано с meta-тегами, а не с выводом данных из базы.

## Запуск

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8039
```

Открыть сайт:

```text
http://127.0.0.1:8039/
```

## Проверка

```bash
python manage.py check
python manage.py migrate
```

Главная страница должна открываться без ошибок и содержать meta-теги в блоке `<head>`.
