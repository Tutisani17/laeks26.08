from django.shortcuts import render
from .models import Post

def latest_three_posts(request):
    posts = Post.objects.filter(is_published=True).order_by('-created_at')[:3]
    return render(request, 'blog/latest_posts.html', {'posts': posts})