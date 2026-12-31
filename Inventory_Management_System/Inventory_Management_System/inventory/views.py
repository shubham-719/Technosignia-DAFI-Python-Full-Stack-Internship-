from rest_framework import viewsets, filters, mixins
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Product
from .serializers import ProductSerializer


# Health Check API
@api_view(['GET'])
def health_check(request):
    return Response({
        "status": "success",
        "message": "Inventory Management API is running",
        "project": "Inventory Management System",
        "day": 29
    })


# Product CRUD APIs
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

    # Search functionality
    filter_backends = [filters.SearchFilter]

    search_fields = ['name', 'sku']

    # Day 29 - Soft Delete Product
    def perform_destroy(self, instance):

        instance.is_active = False

        instance.save(
            update_fields=['is_active', 'updated_at']
        )