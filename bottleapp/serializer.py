from bottleapp.models import *
from rest_framework.serializers import ModelSerializer 
from rest_framework import serializers 

class Login_Serializer(ModelSerializer):
    class Meta:
        model = LoginModel
        fields = '__all__'


class UserSerializer(ModelSerializer):
    class Meta:
        model=UserModel
        fields = '__all__'


class GiftSerializer(ModelSerializer):
    class Meta:
        model=GiftModel
        fields = '__all__'


class AddAccountSerializer(ModelSerializer):
    class Meta:
        model = AccountModel
        fields = '__all__'


class ViewRewardSerializer(ModelSerializer):
    product_image = serializers.FileField(source='PRODUCTID.Image')
    product_name = serializers.CharField(source='PRODUCTID.Giftname')
    class Meta:
        model = ClaimProduct
        fields = ['USERID', 'PRODUCTID', 'product_image', 'date', 'product_name', 'totalRewardSpend']


class AccountSerializer(ModelSerializer):
    class Meta:
        model = AccountModel
        fields = ['accountno', 'IFSC_code', 'bank_name', 'id']