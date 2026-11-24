from xml.etree.ElementInclude import include

from django.urls import path
from .views import ProductViewSet, CategoryListView, CategoryDetailView,CartViewSet

from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('products',ProductViewSet,basename='products')
router.register('carts',CartViewSet,basename='carts')


urlpatterns = [


    path('categories/<slug:slug>',CategoryDetailView.as_view(),name='category'),
]

urlpatterns += router.urls