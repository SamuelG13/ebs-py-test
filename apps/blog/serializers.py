from rest_framework import serializers

from apps.blog.models import Blog, Category, Comment


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


class CommentSerializer(serializers.ModelSerializer):
    blog_id = serializers.PrimaryKeyRelatedField(source="blog", queryset=Blog.objects.all())

    class Meta:
        model = Comment
        fields = ("id", "blog_id", "text")


class CommentReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ("id", "text")


class BlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = (
            "id",
            "title",
            "slug",
            "body",
            "posted",
            "enabled",
            "category",
            "comments",
        )

    comments = CommentReadSerializer(
        many=True,
        read_only=True,
    )
