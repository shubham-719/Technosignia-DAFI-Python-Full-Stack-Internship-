from django.db import transaction
from rest_framework import serializers

from .models import Category, Supplier, Product, StockMovement
from .services import get_available_stock, create_stock_movement


# 1. Category Serializer - Day 30
class CategorySerializer(serializers.ModelSerializer):

    name = serializers.CharField(
        max_length=100,
        required=True,
        allow_blank=False
    )

    class Meta:
        model = Category
        fields = '__all__'
        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]

    # Category Name Validation
    def validate_name(self, value):

        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Category name is required."
            )

        categories = Category.objects.filter(
            name__iexact=value
        )

        if self.instance is not None:
            categories = categories.exclude(
                pk=self.instance.pk
            )

        if categories.exists():
            raise serializers.ValidationError(
                "Category already exists."
            )

        return value


# 2. Supplier Serializer - Day 30
class SupplierSerializer(serializers.ModelSerializer):

    name = serializers.CharField(
        max_length=120,
        required=True,
        allow_blank=False
    )

    email = serializers.EmailField(
        max_length=254,
        required=True,
        allow_blank=False
    )

    class Meta:
        model = Supplier
        fields = '__all__'
        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]

    # Supplier Name Validation
    def validate_name(self, value):

        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Supplier name is required."
            )

        return value

    # Supplier Email Validation
    def validate_email(self, value):

        value = value.strip().lower()

        suppliers = Supplier.objects.filter(
            email__iexact=value
        )

        if self.instance is not None:
            suppliers = suppliers.exclude(
                pk=self.instance.pk
            )

        if suppliers.exists():
            raise serializers.ValidationError(
                "Supplier email already exists."
            )

        return value


# 3. Product Serializer
class ProductSerializer(serializers.ModelSerializer):

    available_stock = serializers.SerializerMethodField()

    quantity = serializers.IntegerField(
        write_only=True,
        required=True,
        min_value=1,
        max_value=2147483647
    )

    sku = serializers.CharField(
        max_length=40,
        required=True,
        allow_blank=False
    )

    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = [
            'id',
            'is_active',
            'created_at',
            'updated_at'
        ]

    # Quantity required only during creation
    def get_fields(self):

        fields = super().get_fields()

        if self.instance is not None:
            fields["quantity"].required = False

        return fields

    # Calculate Available Stock
    def get_available_stock(self, obj):
        return get_available_stock(obj)

    # Product Name Validation
    def validate_name(self, value):

        if not value.strip():
            raise serializers.ValidationError(
                "Product name is required."
            )

        return value.strip()

    # Duplicate SKU Validation
    def validate_sku(self, value):

        value = value.strip().upper()

        products = Product.objects.filter(
            sku__iexact=value
        )

        if self.instance is not None:
            products = products.exclude(
                pk=self.instance.pk
            )

        if products.exists():
            raise serializers.ValidationError(
                "SKU already exists."
            )

        return value

    # Price Validation
    def validate_price(self, value):

        if value <= 0:
            raise serializers.ValidationError(
                "Price must be greater than zero."
            )

        return value

    # Reorder Level Validation
    def validate_reorder_level(self, value):

        if value < 0:
            raise serializers.ValidationError(
                "Reorder level cannot be negative."
            )

        return value

    # Prevent Direct Stock Updates
    def validate(self, attrs):

        if self.instance is not None:

            if "quantity" in attrs:
                raise serializers.ValidationError({
                    "quantity": "Use stock movements to update stock."
                })

            if "available_stock" in self.initial_data:
                raise serializers.ValidationError({
                    "available_stock": "This field is read-only."
                })

        return attrs

    # Create Product With Initial Stock
    @transaction.atomic
    def create(self, validated_data):

        quantity = validated_data.pop("quantity")

        product = Product.objects.create(
            **validated_data
        )

        create_stock_movement(
            product=product,
            kind="STOCK_IN",
            quantity=quantity
        )

        return product

    # Update Product Details
    @transaction.atomic
    def update(self, instance, validated_data):

        return super().update(instance, validated_data)


# 4. Stock Movement Serializer
class StockMovementSerializer(serializers.ModelSerializer):

    class Meta:
        model = StockMovement
        fields = '__all__'

    # Quantity Validation
    def validate_quantity(self, value):

        if value <= 0:
            raise serializers.ValidationError(
                "Quantity must be greater than zero."
            )

        return value

    # Stock Movement Type Validation
    def validate_kind(self, value):

        if value not in ["STOCK_IN", "STOCK_OUT"]:
            raise serializers.ValidationError(
                "Invalid stock movement type."
            )

        return value

    # Create Stock Movement
    def create(self, validated_data):

        return create_stock_movement(**validated_data)