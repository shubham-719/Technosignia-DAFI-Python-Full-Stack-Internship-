from django.db import transaction
from django.db.models import Sum
from rest_framework.exceptions import ValidationError

from .models import Product, StockMovement


# Calculate Available Stock
def get_available_stock(product):

    stock_in = StockMovement.objects.filter(
        product=product,
        kind="STOCK_IN"
    ).aggregate(total=Sum("quantity"))["total"] or 0

    stock_out = StockMovement.objects.filter(
        product=product,
        kind="STOCK_OUT"
    ).aggregate(total=Sum("quantity"))["total"] or 0

    return stock_in - stock_out


# Create Stock Movement
@transaction.atomic
def create_stock_movement(product, kind, quantity):

    product = Product.objects.select_for_update().get(
        pk=product.pk
    )

    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
        raise ValidationError({
            "quantity": "Quantity must be a positive integer."
        })

    if kind not in ["STOCK_IN", "STOCK_OUT"]:
        raise ValidationError({
            "kind": "Invalid movement type."
        })

    available_stock = get_available_stock(product)

    if kind == "STOCK_OUT":

        if quantity > available_stock:
            raise ValidationError({
                "quantity": f"Only {available_stock} units available."
            })

    return StockMovement.objects.create(
        product=product,
        kind=kind,
        quantity=quantity
    )