from . import views
from django.urls import path

urlpatterns = [
    path('', views.Home , name='shop-home'),
    path('product/', views.Product , name='shop-product'),
]