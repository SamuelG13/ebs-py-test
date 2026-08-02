from django.contrib import admin

from apps.blog.models import Blog, Category, Comment


# admin.site.register(Blog)
@admin.register(Blog)
class BlogSection(admin.ModelAdmin):
    list_display = ("title", "enabled")


admin.site.register(Category)


@admin.register(Comment)
class CommentSection(admin.ModelAdmin):
    list_display = ("text", "blog_title")

    def blog_title(self, obj):
        return obj.blog.title
