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
        "day": 27
    })


# Product GET and POST APIs
class ProductViewSet(
    mixins.CreateModelMixin,
    viewsets.ReadOnlyModelViewSet
):

    queryset = Product.objects.all().order_by('id')

    serializer_class = ProductSerializer

    filter_backends = [filters.SearchFilter]

    search_fields = ['name', 'sku']