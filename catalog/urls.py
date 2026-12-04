from xml.etree.ElementInclude import include


from django.urls import path
from .views import ProductViewSet, CategoryListView, CategoryDetailView, CartViewSet, ReviewViewSet

from rest_framework.routers import DefaultRouter
from rest_framework_nested import routers
from .views import CartItemViewSet
router = routers.DefaultRouter()
router.register('products',ProductViewSet,basename='products')
router.register('carts',CartViewSet,basename='carts')

product_router=routers.NestedDefaultRouter(router,'products',lookup='product')
product_router.register('reviews',ReviewViewSet,basename='product-reviews')
cart_router = routers.NestedDefaultRouter(router, 'carts', lookup='cart')
cart_router.register('items', CartItemViewSet, basename='cart-items')

urlpatterns = [


    path('categories/<slug:slug>',CategoryDetailView.as_view(),name='category'),

]

urlpatterns += router.urls
urlpatterns += product_router.urls
urlpatterns += cart_router.urls