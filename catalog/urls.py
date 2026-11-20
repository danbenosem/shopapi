from django.urls import path
from .views import ProductListView,CategoryListView,CategoryDetailView

urlpatterns = [
    path('api/v1/products/',ProductListView.as_view(),name='product_list'),
    path('api/v1/categories/', CategoryListView.as_view(), name='category_list'),
    path('api/v1/categories/<str:name>/', CategoryDetailView.as_view(), name='category_detail'),
]