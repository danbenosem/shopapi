from rest_framework import permissions
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.mixins import CreateModelMixin, RetrieveModelMixin
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.viewsets import ModelViewSet, GenericViewSet

from .serializers import ProductSerializer, CategorySerializer, CartSerializer

from .models import Product, Category, Cart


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