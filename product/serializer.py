from rest_framework import serializers
from product.models import *

class CategoryDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ProductListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class ProductDetailtSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class RewiewstListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rewiew
        fields = '__all__'

class RewiewsDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rewiew
        fields = '__all__'
