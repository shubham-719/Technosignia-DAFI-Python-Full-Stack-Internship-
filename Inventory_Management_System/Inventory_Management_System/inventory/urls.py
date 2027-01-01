from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    health_check,
    ProductViewSet,
    CategoryViewSet,
    SupplierViewSet
)


# Create API Router
router = DefaultRouter()


# Product APIs
router.register(
    r'products',
    ProductViewSet,
    basename='product'
)


# Category APIs - Day 30
router.register(
    r'categories',
    CategoryViewSet,
    basename='category'
)


# Supplier APIs - Day 30
router.register(
    r'suppliers',
    SupplierViewSet,
    basename='supplier'
)


# URL Patterns
urlpatterns = [
    path('health/', health_check, name='health_check'),
    path('', include(router.urls)),
]