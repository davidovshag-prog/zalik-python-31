from django.urls import path
from .views import ProductListCreateView, ProductDetailView

# Маршрути застосунку products (до них додається префікс api/ з config/urls.py)
urlpatterns = [
    # /api/products/ -> список і створення
    path('products/', ProductListCreateView.as_view(), name='product-list'),
    # /api/products/5/ -> товар з id=5
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product-detail'),
]