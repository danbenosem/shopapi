from rest_framework import permissions
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.mixins import CreateModelMixin, RetrieveModelMixin
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.viewsets import ModelViewSet, GenericViewSet

from .serializers import ProductSerializer, CategorySerializer, CartSerializer, ProductReviewSerializer

from .models import Product, Category, Cart,Review

from rest_framework.generics import get_object_or_404
from rest_framework.mixins import ListModelMixin
from .models import CartItem
from .serializers import CartItemSerializer


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all().filter(is_active=True)
    serializer_class = ProductSerializer

    def get_permissions(self):
        if self.request.method in ['GET','HEAD','OPTIONS']:
            return [AllowAny()]
        return [IsAdminUser()]


class CategoryListView(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class CategoryDetailView(RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'name'


#
# there is another to type this using the @api_view

# @api_view(['GET'])
# def get_product_by_catgeory(request, slug):
#
#     try:
#         category = Category.objects.get(slug=slug)
#         serializer=CategorySerializer(category)
#         return Response(serializer.data,status=status.HTTP_200_OK)
#     except Category.DoesNotExist:
#
#
#         return Response({"Error":}) heard there is a shorter version of this

#
# @permission_classes([AllowAny])
# @api_view(['GET'])
# def get_product(request,slug):
#     category=get_object_or_404(Category,slug=slug)
#     serializer=CategorySerializer(category)
#     return Response(serializer.data,status=status.HTTP_200_OK)


class CartViewSet(CreateModelMixin,RetrieveModelMixin,GenericViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer
    permission_classes = [AllowAny]



class ReviewViewSet(ModelViewSet):
    serializer_class = ProductReviewSerializer
    permission_classes = [AllowAny]
    queryset = Review.objects.all()


    def get_queryset(self):
        return Review.objects.filter(product_id=self.kwargs['product_pk'])

    def get_permissions(self):
        if self.request.method in ['GET','HEAD', 'OPTIONS']:
            return [AllowAny()]
        return [IsAuthenticated()]

    def get_serializer_context(self):
        return {'user':self.request.user,'product':self.kwargs['product_pk']}



class CartItemViewSet(ListModelMixin, GenericViewSet):
    serializer_class = CartItemSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        cart = get_object_or_404(Cart, pk=self.kwargs['cart_pk'])
        return (
            CartItem.objects
            .filter(cart=cart)
            .select_related('product__category')
            .order_by('pk')
        )