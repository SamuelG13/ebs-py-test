from django.urls import path
from rest_framework.routers import DefaultRouter

from apps.blog.views import BlogCreateView, BlogItemView, BlogListView, CategoryViewSet, CommentAttachView

router = DefaultRouter(trailing_slash=False)
router.register(
    r"blog/categories",
    CategoryViewSet,
    basename="category",
)

urlpatterns = [
    path("blog", BlogListView.as_view(), name="blog_list"),
    path("blog/create", BlogCreateView.as_view(), name="blog_create"),
    path("blog/comment", CommentAttachView.as_view(), name="comment_attach"),
    path("blog/<int:pk>", BlogItemView.as_view(), name="blog_item"),
    *router.urls,
]
