from . import views
from django.urls import path

urlpatterns = [
    path('', views.Home, name='blog-home'),
    path('about/', views.About, name='blog-about'),

]