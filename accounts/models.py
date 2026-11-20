from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.

class User (AbstractUser):
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=11)


    USERNAME_FIELD='email'
    REQUIRED_FIELDS=['username','phone']


    def _str_(self):
        return self.email



class Address (models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE, related_name='addresses'  )
    recipient_name= models.CharField(max_length=11,blank=True,null=True)
    line1= models.CharField(max_length=255,blank=True,null=True)
    line2= models.CharField(max_length=255, blank=True, null=True)
    state=models.CharField(max_length=50)
    phone= models.CharField(max_length=11,blank=True,null=True)
    is_default= models.BooleanField(default=False)
    city= models.CharField(max_length=11,blank=True,null=True)

    class Meta:
        verbose_name_plural="addresses"
        constraints=[
            models.UniqueConstraint(
                fields=["user"],
                name="unique_user_address",
            )
        ]


    def _str_(self):
        return f"{self.user} {self.line1}"

