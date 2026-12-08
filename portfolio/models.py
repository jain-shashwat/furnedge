from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Project(models.Model):
    """A completed job – shown in the Projects portfolio (the fixed catalog of past work)."""
    SECTORS = [
        ('residential', 'Residential'),
        ('kitchen', 'Modular Kitchen'),
        ('commercial', 'Commercial / Office'),
        ('government', 'Government / Institutional'),
        ('hospitality', 'Hospitality'),
    ]
    title = models.CharField(max_length=140)
    slug = models.SlugField(unique=True, blank=True)
    sector = models.CharField(max_length=20, choices=SECTORS, default='residential')
    client_name = models.CharField(max_length=120, blank=True)
    location = models.CharField(max_length=120, blank=True)
    year = models.PositiveIntegerField(null=True, blank=True)
    area = models.CharField(max_length=60, blank=True, help_text='e.g. 1,800 sq.ft / 240 workstations')
    scope = models.CharField(max_length=240, blank=True, help_text='Short scope of work')
    summary = models.CharField(max_length=240)
    description = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to='projects/', blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-year', '-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('portfolio:detail', args=[self.slug])

    @property
    def facts(self):
        return [(label, value) for label, value in [
            ('Client', self.client_name), ('Location', self.location), ('Year', self.year),
            ('Size', self.area), ('Sector', self.get_sector_display()),
        ] if value]


class ProjectImage(models.Model):
    project = models.ForeignKey(Project, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='projects/gallery/')
    caption = models.CharField(max_length=120, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']
