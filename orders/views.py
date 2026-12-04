from rest_framework.mixins import ListModelMixin
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import GenericViewSet
from rest_framework.generics import get_object_or_404

from .models import Order, OrderItem
from .serializers import OrderSerializer, OrderItemSerializer, CreateOrderSerializer
from rest_framework.mixins import ListModelMixin, RetrieveModelMixin



class OrderViewSet(ListModelMixin, RetrieveModelMixin, GenericViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user=self.request.user
        if user.is_staff:
            return Order.objects.all()
        return  Order.objects.filter(user=user)

    def get_serializer_class(self):
        if self.action== "create":
            return CreateOrderSerializer
        return OrderSerializer




class OrderItemViewSet(ListModelMixin, GenericViewSet):
    serializer_class = OrderItemSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        order = get_object_or_404(
            Order,
            pk=self.kwargs['order_pk'],
            user=self.request.user
        )

        return (
            OrderItem.objects
            .filter(order=order)
            .select_related('product__category')
            .order_by('pk')
        )
