from django.db import models


class HeroSlide(models.Model):
    """Slides for the home page banner. Upload wide photos (1920x900 recommended)."""
    eyebrow = models.CharField(max_length=80, blank=True, help_text='Small text above the title')
    title = models.CharField(max_length=120)
    subtitle = models.CharField(max_length=240, blank=True)
    image = models.ImageField(upload_to='hero/', blank=True)
    button_text = models.CharField(max_length=40, default='Explore Catalog')
    button_link = models.CharField(max_length=200, default='/catalog/')
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title


class Testimonial(models.Model):
    PROJECT_TYPES = [
        ('kitchen', 'Modular Kitchen'),
        ('interior', 'Interior Design'),
        ('government', 'Government / Institutional'),
        ('furniture', 'Furniture'),
        ('other', 'Other'),
    ]
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=120, blank=True, help_text='e.g. Homeowner, Noida / Procurement Officer')
    project_type = models.CharField(max_length=20, choices=PROJECT_TYPES, default='kitchen')
    message = models.TextField()
    rating = models.PositiveSmallIntegerField(default=5, choices=[(i, f'{i} ★') for i in range(1, 6)])
    photo = models.ImageField(upload_to='testimonials/', blank=True)
    video_url = models.URLField(blank=True, help_text='Optional YouTube link of a video testimonial')
    is_approved = models.BooleanField(default=False, help_text='Only approved testimonials appear on the site')
    is_featured = models.BooleanField(default=False, help_text='Show on the home page')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-is_featured', '-created_at']

    def __str__(self):
        return f'{self.name} ({self.get_rating_display()})'

    @property
    def initials(self):
        return ''.join(p[0] for p in self.name.split()[:2]).upper()

    @property
    def stars(self):
        return range(self.rating)


class Client(models.Model):
    """Organisations served – shown in the 'Trusted by' strip."""
    name = models.CharField(max_length=120)
    logo = models.ImageField(upload_to='clients/', blank=True)
    is_government = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Enquiry(models.Model):
    TYPES = [
        ('kitchen', 'Modular Kitchen'),
        ('interior', 'Interior Design'),
        ('government', 'Government / Bulk Supply'),
        ('product', 'Catalog Product'),
        ('other', 'Something else'),
    ]
    BUDGETS = [
        ('', 'Select budget (optional)'),
        ('<2L', 'Under ₹2 Lakh'),
        ('2-5L', '₹2 – 5 Lakh'),
        ('5-10L', '₹5 – 10 Lakh'),
        ('10L+', 'Above ₹10 Lakh'),
        ('tender', 'Tender / PO based'),
    ]
    STATUS = [('new', 'New'), ('contacted', 'Contacted'), ('won', 'Converted'), ('closed', 'Closed')]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    city = models.CharField(max_length=80, blank=True)
    enquiry_type = models.CharField(max_length=20, choices=TYPES, default='kitchen')
    budget = models.CharField(max_length=10, choices=BUDGETS, blank=True)
    product = models.ForeignKey('catalog.Product', null=True, blank=True, on_delete=models.SET_NULL)
    message = models.TextField(blank=True)
    status = models.CharField(max_length=12, choices=STATUS, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Enquiries'

    def __str__(self):
        return f'{self.name} – {self.get_enquiry_type_display()}'
