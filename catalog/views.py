from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, render

from .models import Brochure, Category, Product


def product_list(request):
    products = Product.objects.filter(is_active=True).select_related('category')
    active = None
    cat = request.GET.get('category')
    if cat:
        active = Category.objects.filter(slug=cat).first()
        if active:
            products = products.filter(category=active)
    q = request.GET.get('q', '').strip()
    if q:
        products = products.filter(Q(name__icontains=q) | Q(code__icontains=q) |
                                   Q(short_description__icontains=q) | Q(material__icontains=q))
    page = Paginator(products, 12).get_page(request.GET.get('page'))
    return render(request, 'catalog/list.html', {
        'page': page,
        'categories': Category.objects.annotate(n=Count('products', filter=Q(products__is_active=True))),
        'active': active,
        'q': q,
        'brochures': Brochure.objects.filter(is_active=True)[:3],
    })


def product_detail(request, slug):
    product = get_object_or_404(Product.objects.select_related('category'), slug=slug, is_active=True)
    related = Product.objects.filter(category=product.category, is_active=True).exclude(pk=product.pk)[:4]
    return render(request, 'catalog/detail.html', {'product': product, 'related': related})


def brochures(request):
    return render(request, 'catalog/brochures.html', {
        'brochures': Brochure.objects.filter(is_active=True),
    })
