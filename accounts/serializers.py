


from rest_framework import serializers

from .models import User,Address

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

class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model=Address
        exclude=['user']
        read_only_fields=['id','user']
        fields=['id','user','first_name','city','line1']
