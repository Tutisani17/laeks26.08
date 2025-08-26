from django.urls import path
from . import views

urlpatterns = [
    path('latest-posts/', views.latest_three_posts, name='latest_posts'),
]