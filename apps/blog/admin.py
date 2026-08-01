from django.contrib import admin

from apps.blog.models import Blog, Category


# admin.site.register(Blog)
@admin.register(Blog)
class BlogSection(admin.ModelAdmin):
    list_display = ("title", "enabled")


admin.site.register(Category)
