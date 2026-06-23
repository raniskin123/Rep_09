from django.shortcuts import render


def index(request):
    """Главная страница проекта с корректными SEO- и social meta-тегами."""
    meta = {
        "title": "Проект 9 — оптимизированное Django-приложение",
        "description": (
            "Учебное Django-приложение для демонстрации исправленной структуры "
            "шаблона, корректных meta-тегов и подготовки страницы к индексации."
        ),
        "keywords": "Django, meta-теги, SEO, Open Graph, оптимизация веб-приложения",
        "author": "МДК 09.02",
        "canonical_url": request.build_absolute_uri(request.path),
        "site_name": "Проект 9",
    }
    sections = [
        {
            "title": "Корректные meta-теги",
            "text": "Добавлены title, description, keywords, robots, canonical, Open Graph и Twitter Card.",
        },
        {
            "title": "Чистая структура кода",
            "text": "Из представления удалены лишние импорты, заглушки и обращения к модели без необходимости.",
        },
        {
            "title": "Готовность к демонстрации",
            "text": "Главная страница открывается без ошибок и содержит понятное описание проекта.",
        },
    ]
    return render(request, "index.html", {"meta": meta, "sections": sections})
