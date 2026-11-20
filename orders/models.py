from django.db import models

from catalog.models import Product
from shopapi import settings


# Create your models here.
class Order(models.Model):
    class Status(models.TextChoices):
        PENDING='pending','Pending'
        PAID= 'paid','Paid'
        SHIPPED='shipped','Shipped'
        DELIVERED = 'delivered','Delivered'


    user=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    status=models.CharField(max_length=10, choices=Status, default=Status.PENDING)
    shipping_address=models.JSONField(blank=True, null=True)
    total=models.DecimalField(max_digits=12,decimal_places=2)
    created_at=models.DateTimeField(auto_now_add=True)



class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE,related_name='items')
    product = models.ForeignKey('catalog.Product', on_delete=models.CASCADE)
    product_name=models.CharField(max_length=255)
    quantity=models.PositiveIntegerField()