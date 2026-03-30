# store/urls.py

from django.urls import path
from . import views
from .views import search_products

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<int:id>/', views.category_view, name='category'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    path('search/', search_products, name='search_products'),
]