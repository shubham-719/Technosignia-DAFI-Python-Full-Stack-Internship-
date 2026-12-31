from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


# 1. Category Model
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


# 2. Supplier Model
class Supplier(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


# 3. Product Model
class Product(models.Model):
    sku = models.CharField(max_length=40, unique=True)
    name = models.CharField(max_length=150, db_index=True)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))]
    )

    reorder_level = models.PositiveIntegerField(default=5)
    is_active = models.BooleanField(default=True)

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products"
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.PROTECT,
        related_name="products"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gte=0),
                name="nonnegative_price"
            )
        ]

    def __str__(self):
        return f"{self.sku} - {self.name}"


# 4. Stock Movement Model
class StockMovement(models.Model):

    class Kind(models.TextChoices):
        IN = "STOCK_IN", "Stock In"
        OUT = "STOCK_OUT", "Stock Out"

    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="movements"
    )

    kind = models.CharField(
        max_length=10,
        choices=Kind.choices
    )

    quantity = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(quantity__gt=0),
                name="positive_units"
            ),
            models.CheckConstraint(
                condition=models.Q(
                    kind__in=["STOCK_IN", "STOCK_OUT"]
                ),
                name="valid_kind"
            )
        ]

    def __str__(self):
        return f"{self.product.name} - {self.kind} - {self.quantity}"
    