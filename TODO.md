# TODO — Магазин электротоваров

## Документация (.md файлы)
- [x] tasks.md — список задач по проекту
- [x] plan.md — план разработки
- [x] project.md — описание проекта
- [x] rules.md — правила и договорённости

## Исправление критических ошибок ✅
- [x] cart/cart.py — исправить импорт `from myshop.models import Product` и отступы
- [x] cart/views.py — исправить импорт `from myshop.models import Product`
- [x] myshop/templates/home.html — исправить `product.title` → `product.name`
- [x] myshop/views.py — реализовать функции product_list, category_products, product_detail
- [x] Shop/urls.py — подключить маршруты myshop и cart, настроить MEDIA
- [x] cart/urls.py — добавлена закрывающая скобка `]`
- [x] Shop/settings.py — добавлен STATICFILES_DIRS

## Улучшения ✅
- [x] Shop/settings.py — сменить LANGUAGE_CODE на 'ru-ru'
- [x] Создать базовый шаблон templates/base.html со стилями
- [x] Улучшить home.html (наследование от base.html, карточки товаров)
- [x] Создать шаблон корзины cart/templates/cart/cart_detail.html
- [x] Создать шаблон детальной страницы товара myshop/templates/product_detail.html
- [x] Создать статические файлы (CSS)

