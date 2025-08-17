# blog/views.py

from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from .models import Post, Comment, Category
from .forms import CommentForm

# List all published blog posts
def blog_index(request):
    posts = Post.objects.filter(is_published=True).order_by("-created_on")
    return render(request, "blog/index.html", {"posts": posts})

# Show posts in a specific category
def blog_category(request, category):
    category_obj = get_object_or_404(Category, slug=category)
    posts = Post.objects.filter(categories=category_obj, is_published=True).order_by("-created_on")
    context = {
        "category": category_obj,
        "posts": posts,
    }
    return render(request, "blog/category.html", context)

# Display a single blog post and handle comments
def blog_detail(request, pk):
    post = get_object_or_404(Post, pk=pk, is_published=True)
    comments = Comment.objects.filter(post=post, approved=True)
    form = CommentForm()

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            Comment.objects.create(
                author=form.cleaned_data["author"],
                body=form.cleaned_data["body"],
                post=post,
            )
            return HttpResponseRedirect(request.path_info)  # Refresh page to show new comment

    context = {
        "post": post,
        "comments": comments,
        "form": form,
    }
    return render(request, "blog/detail.html", context)
