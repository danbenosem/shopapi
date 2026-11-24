


from rest_framework import serializers

from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','email','first_name','last_name']

        readonly_fields=['id','username']

class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,style={'input_type':'password'} )
    class Meta:
        model=User
        fields=['username','email','first_name','last_name','password','phone']