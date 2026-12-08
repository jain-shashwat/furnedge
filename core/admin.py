from django.contrib import admin

from .models import Client, Enquiry, HeroSlide, Testimonial

admin.site.site_header = 'FURNEDGE Admin'
admin.site.site_title = 'FURNEDGE Admin'
admin.site.index_title = 'Manage website content'


@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active')
    list_editable = ('order', 'is_active')


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'project_type', 'rating', 'is_approved', 'is_featured', 'created_at')
    list_editable = ('is_approved', 'is_featured')
    list_filter = ('is_approved', 'is_featured', 'project_type', 'rating')
    search_fields = ('name', 'message')
    actions = ['approve']

    @admin.action(description='Approve selected testimonials')
    def approve(self, request, queryset):
        queryset.update(is_approved=True)


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_government', 'order')
    list_editable = ('is_government', 'order')


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'enquiry_type', 'budget', 'city', 'status', 'created_at')
    list_editable = ('status',)
    list_filter = ('status', 'enquiry_type', 'created_at')
    search_fields = ('name', 'phone', 'email', 'message')
    readonly_fields = ('created_at',)
