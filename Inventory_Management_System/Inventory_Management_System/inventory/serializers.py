from rest_framework import serializers
from .models import Category, Supplier, Product, StockMovement
from .services import get_available_stock, create_stock_movement


# 1. Category Serializer
class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = '__all__'


# 2. Supplier Serializer
class SupplierSerializer(serializers.ModelSerializer):

    class Meta:
        model = Supplier
        fields = '__all__'


# 3. Product Serializer
class ProductSerializer(serializers.ModelSerializer):

    available_stock = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = '__all__'

    def get_available_stock(self, obj):
        return get_available_stock(obj)

    def validate_sku(self, value):
        value = value.strip().upper()

        products = Product.objects.filter(sku__iexact=value)

        if self.instance:
            products = products.exclude(pk=self.instance.pk)

        if products.exists():
            raise serializers.ValidationError(
                "SKU already exists."
            )

        return value

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Price cannot be negative."
            )

        return value

    def validate_reorder_level(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Reorder level cannot be negative."
            )

        return value


# 4. Stock Movement Serializer
class StockMovementSerializer(serializers.ModelSerializer):

    class Meta:
        model = StockMovement
        fields = '__all__'

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Quantity must be greater than zero."
            )

        return value

    def validate_kind(self, value):
        if value not in ["STOCK_IN", "STOCK_OUT"]:
            raise serializers.ValidationError(
                "Invalid stock movement type."
            )

        return value

    def create(self, validated_data):
        return create_stock_movement(**validated_data)