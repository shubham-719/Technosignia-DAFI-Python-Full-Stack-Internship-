from django.db.models.deletion import ProtectedError

from rest_framework import viewsets, filters, mixins
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError

from .models import Category, Supplier, Product

from .serializers import (
    CategorySerializer,
    SupplierSerializer,
    ProductSerializer
)


# 1. Health Check API
@api_view(['GET'])
def health_check(request):
    return Response({
        "status": "success",
        "message": "Inventory Management API is running",
        "project": "Inventory Management System",
        "day": 30
    })


# 2. Category CRUD APIs - Day 30
class CategoryViewSet(viewsets.ModelViewSet):

    queryset = Category.objects.all().order_by('id')

    serializer_class = CategorySerializer

    filter_backends = [filters.SearchFilter]

    search_fields = ['name']

    # Prevent deletion of referenced categories
    def perform_destroy(self, instance):

        try:
            instance.delete()

        except ProtectedError:
            raise ValidationError({
                "category": [
                    "Cannot delete category because products are linked to it."
                ]
            })


# 3. Supplier CRUD APIs - Day 30
class SupplierViewSet(viewsets.ModelViewSet):

    queryset = Supplier.objects.all().order_by('id')

    serializer_class = SupplierSerializer

    filter_backends = [filters.SearchFilter]

    search_fields = ['name', 'email']

    # Prevent deletion of referenced suppliers
    def perform_destroy(self, instance):

        try:
            instance.delete()

        except ProtectedError:
            raise ValidationError({
                "supplier": [
                    "Cannot delete supplier because products are linked to it."
                ]
            })


# 4. Product CRUD APIs
class ProductViewSet(
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.ReadOnlyModelViewSet
):

    # Display only active products
    queryset = Product.objects.filter(
        is_active=True
    ).order_by('id')

    serializer_class = ProductSerializer

    filter_backends = [filters.SearchFilter]

    search_fields = ['name', 'sku']

    # Day 29 - Soft Delete Product
    def perform_destroy(self, instance):

        instance.is_active = False

        instance.save(
            update_fields=['is_active', 'updated_at']
        )