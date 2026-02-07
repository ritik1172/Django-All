from django.urls import path, re_path
from . import views

# Dynamic URL patterns for blog  -- path
urlpatterns = [
    path('post/<int:post_id>/', views.Post, name='post_detail'),
    path('user/<str:username>/', views.UserProfile, name='user_profile'),
    
    path('article/<int:year>/<int:month>/', views.Article_Detail, name='article_detail'),
    
    
    # re-path for article year
    re_path(r'^article/(?P<year>[0-9]{4})/$', views.ArticleByYear, name='article_by_year'),
]


