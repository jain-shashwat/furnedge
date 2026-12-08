from django.conf import settings

from catalog.models import Category


def site_info(request):
    return {
        'site': settings.SITE_INFO,
        'nav_categories': Category.objects.all()[:8],
    }
