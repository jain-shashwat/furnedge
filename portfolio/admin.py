from django.contrib import admin

from .models import Project, ProjectImage


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 3


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'sector', 'client_name', 'location', 'year', 'is_featured', 'order')
    list_editable = ('is_featured', 'order')
    list_filter = ('sector', 'year', 'is_featured')
    search_fields = ('title', 'client_name', 'location')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ProjectImageInline]
