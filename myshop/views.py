from django.shortcuts import render, get_object_or_404
from .models import Category, Product


def product_list(request):
    """Главная страница — список всех доступных товаров"""
    products = Product.objects.filter(is_available=True)
    categories = Category.objects.all()
    return render(
        request,
        "home.html",
        {"products": products, "categories": categories},
    )


def category_products(request, slug):
    """Страница товаров определённой категории"""
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category, is_available=True)
    categories = Category.objects.all()
    return render(
        request,
        "home.html",
        {
            "products": products,
            "categories": categories,
            "current_category": category,
        },
    )


def product_detail(request, slug):
    """Детальная страница товара"""
    product = get_object_or_404(Product, slug=slug, is_available=True)
    return render(
        request,
        "product_detail.html",
        {"product": product},
    )

