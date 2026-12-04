from rest_framework import serializers
from .models import Product, Category, Cart, CartItem,Review



class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class ProductSerializer(serializers.ModelSerializer):

    category = CategorySerializer(read_only=True)

    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source='category', write_only=True
    )

    class Meta:
        model = Product

        fields = '__all__'


class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer()
    total_price = serializers.SerializerMethodField(
        method_name='get_total_price'
    )

    class Meta:
        model = CartItem
        fields = ['product','quantity','total_price']

    def get_total_price(self, item: CartItem):
        return item.quantity * item.product.price


class CartSerializer(serializers.ModelSerializer):
    cart_id=serializers.UUIDField(read_only=True)
    items = CartItemSerializer(many=True)
    total_amount = serializers.SerializerMethodField(
        method_name='get_total_amount'
    )
    class Meta:
        model = Cart
        fields = ['cart_id','items','total_amount']

    def get_total_amount(self, cart: Cart):
        return sum(item.quantity * item.product.price for item in cart.items.all())




class ProductReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['rating','comment','product','user']
        read_only_fields=['product','user']


    def create(self,validated_data):
        product_id=self.context['product']
        user=self.context['user']
        return Review.objects.create(user=user,product_id=product_id,**validated_data)

