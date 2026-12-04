
from rest_framework import serializers
from catalog.serializers import ProductSerializer
from .models import Order, OrderItem


class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    total_price = serializers.SerializerMethodField(
        method_name='get_total_price'
    )

    class Meta:
        model = OrderItem
        fields = ['product', 'product_name', 'quantity', 'total_price']

    def get_total_price(self, item: OrderItem):
        return item.quantity * item.product.price


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    total = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        read_only=True
    )

    class Meta:
        model = Order
        fields = [
            'id',
            'status',
            'shipping_address',
            'items',
            'total',
            'created_at'
        ]
        read_only_fields = ['id', 'status', 'created_at']


class CreateOrderSerializer(serializers.ModelSerializer):
    cart_id = serializers.UUIDField()