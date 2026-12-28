from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import health_check, ProductViewSet


# Create Router
router = DefaultRouter()

# Register Product API
router.register('products', ProductViewSet, basename='product')


# URL Patterns
urlpatterns = [
    path('health/', health_check, name='health_check'),
    path('', include(router.urls)),
]