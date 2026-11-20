from django.shortcuts import render, get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from . import serializers
from .serializers import  ProductSerializer,CategorySerializer

from .models import Product,Category

from rest_framework.mixins import ListModelMixin






class ProductListView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]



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