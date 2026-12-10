from rest_framework import generics
from .models import Product
from .serializers import ProductSerializer


# GET /api/products/  -> список товарів
# POST /api/products/ -> створення нового товару
class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()  # звідки беремо дані (всі товари)
    serializer_class = ProductSerializer  # чим перетворюємо дані


# GET /api/products/<id>/ -> один товар за його номером
class ProductDetailView(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer