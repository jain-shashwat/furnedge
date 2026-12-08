from django.contrib import messages
from django.http import Http404
from django.shortcuts import redirect, render

from catalog.models import Brochure, Category, Product
from portfolio.models import Project

from .forms import EnquiryForm, TestimonialForm
from .models import Client, HeroSlide, Testimonial
from .services_data import SERVICES


def home(request):
    return render(request, 'core/home.html', {
        'slides': HeroSlide.objects.filter(is_active=True),
        'categories': Category.objects.all()[:6],
        'featured_products': Product.objects.filter(is_active=True, is_featured=True).select_related('category')[:8],
        'featured_projects': Project.objects.filter(is_featured=True)[:6],
        'testimonials': Testimonial.objects.filter(is_approved=True)[:6],
        'clients': Client.objects.all(),
        'services': SERVICES,
        'form': EnquiryForm(initial={'enquiry_type': 'kitchen'}),
    })


def about(request):
    return render(request, 'core/about.html', {
        'clients': Client.objects.all(),
        'services': SERVICES,
    })


def services(request):
    return render(request, 'core/services.html', {'services': SERVICES})


def service_detail(request, slug):
    service = SERVICES.get(slug)
    if not service:
        raise Http404
    products = Product.objects.filter(is_active=True, category__slug__in=service['category_slugs']).select_related('category')[:8]
    projects = Project.objects.filter(sector=service['sector'])[:3]
    return render(request, 'core/service_detail.html', {
        'service': service,
        'slug': slug,
        'products': products,
        'projects': projects,
        'testimonials': Testimonial.objects.filter(is_approved=True, project_type=service['enquiry_type'])[:3],
        'brochures': Brochure.objects.filter(is_active=True)[:3],
        'form': EnquiryForm(initial={'enquiry_type': service['enquiry_type']}),
    })


def testimonials(request):
    if request.method == 'POST':
        form = TestimonialForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Your review has been submitted and will appear once approved.')
            return redirect('core:testimonials')
    else:
        form = TestimonialForm()
    items = Testimonial.objects.filter(is_approved=True)
    kind = request.GET.get('type', '')
    if kind:
        items = items.filter(project_type=kind)
    return render(request, 'core/testimonials.html', {
        'testimonials': items,
        'types': Testimonial.PROJECT_TYPES,
        'active_type': kind,
        'form': form,
    })


def _enquiry_view(request, template, extra=None):
    product = None
    slug = request.GET.get('product')
    if slug:
        product = Product.objects.filter(slug=slug).first()
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Our team will call you within 24 hours.')
            return redirect(request.POST.get('next') or 'core:contact')
    else:
        initial = {}
        if product:
            initial = {'product': product.pk, 'enquiry_type': 'product',
                       'message': f'I am interested in {product.name} ({product.code}).'}
        elif request.GET.get('type'):
            initial = {'enquiry_type': request.GET['type']}
        form = EnquiryForm(initial=initial)
    ctx = {'form': form, 'product': product}
    ctx.update(extra or {})
    return render(request, template, ctx)


def contact(request):
    return _enquiry_view(request, 'core/contact.html')


def quote(request):
    return _enquiry_view(request, 'core/quote.html')


def enquiry_submit(request):
    """Handles enquiry forms embedded on other pages (home, service pages)."""
    if request.method != 'POST':
        return redirect('core:contact')
    form = EnquiryForm(request.POST)
    nxt = request.POST.get('next') or '/'
    if form.is_valid():
        form.save()
        messages.success(request, 'Thank you! Our team will call you within 24 hours.')
    else:
        messages.error(request, 'Please check the form: ' + '; '.join(
            f'{form.fields[f].label or f}: {e[0]}' for f, e in form.errors.items()))
    if not nxt.startswith('/'):
        nxt = '/'
    return redirect(nxt + '#enquire')
