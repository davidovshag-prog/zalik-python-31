from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),  # адмінка Django
    path('api/', include('products.urls')),  # підключаємо маршрути товарів під префіксом api/
    path('api-auth/', include('rest_framework.urls')),  # кнопка Log in в Browsable API
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),  # логін -> отримуємо access і refresh токени
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),  # за refresh-токеном отримуємо новий access
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),  # схема API (для Swagger)
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),  # сторінка Swagger
]