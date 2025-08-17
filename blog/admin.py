# blog/admin.py

from django.contrib import admin
from .models import Category, Post, Comment

# Inline admin for comments under posts
class CommentInline(admin.TabularInline):
    model = Comment
    extra = 1
    readonly_fields = ("created_on",)
    fields = ("author", "body", "approved", "created_on")

# Category admin
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)
    ordering = ("name",)

# Post admin with comments inline
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "created_on", "last_modified", "is_published")
    list_filter = ("categories", "created_on", "is_published")
    search_fields = ("title", "body")
    filter_horizontal = ("categories",)
    prepopulated_fields = {"slug": ("title",)}
    inlines = [CommentInline]

# Comment admin (also accessible separately)
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("author", "post", "approved", "created_on")
    list_filter = ("approved", "created_on")
    search_fields = ("author", "body")
