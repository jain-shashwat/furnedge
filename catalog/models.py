from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=80)
    slug = models.SlugField(unique=True, blank=True)
    description = models.CharField(max_length=240, blank=True)
    image = models.ImageField(upload_to='categories/', blank=True)
    icon = models.CharField(max_length=4, blank=True, help_text='Optional emoji/icon shown when no image')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return f"{reverse('catalog:list')}?category={self.slug}"


class Product(models.Model):
    category = models.ForeignKey(Category, related_name='products', on_delete=models.PROTECT)
    name = models.CharField(max_length=120)
    slug = models.SlugField(unique=True, blank=True)
    code = models.CharField('Catalog code', max_length=30, blank=True, help_text='e.g. FE-MK-101')
    short_description = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='products/', blank=True)
    material = models.CharField(max_length=120, blank=True)
    finish = models.CharField(max_length=120, blank=True)
    dimensions = models.CharField(max_length=120, blank=True)
    warranty = models.CharField(max_length=80, blank=True)
    price_note = models.CharField(max_length=80, blank=True, help_text='e.g. "Starting ₹1,499 / sq.ft" – leave blank for "Price on request"')
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('catalog:detail', args=[self.slug])

    @property
    def specs(self):
        return [(label, value) for label, value in [
            ('Catalog code', self.code), ('Material', self.material), ('Finish', self.finish),
            ('Dimensions', self.dimensions), ('Warranty', self.warranty),
        ] if value]


class ProductImage(models.Model):
    product = models.ForeignKey(Product, related_name='gallery', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='products/gallery/')
    caption = models.CharField(max_length=120, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']


class Brochure(models.Model):
    """Downloadable PDF catalogs given to clients."""
    title = models.CharField(max_length=120)
    description = models.CharField(max_length=240, blank=True)
    file = models.FileField(upload_to='brochures/', blank=True, help_text='Upload the PDF catalog')
    cover = models.ImageField(upload_to='brochures/covers/', blank=True)
    pages = models.PositiveIntegerField(null=True, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title
