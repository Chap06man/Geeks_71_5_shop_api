from rest_framework import serializers
from product.models import *
from django.db.models import Avg

class CategoryDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class CategoryListSerializer(serializers.ModelSerializer):

    products_count = serializers.SerializerMethodField()
    class Meta:
        model = Category
        fields = ['id','name','products_count']

    def get_products_count(self, obj):
        return obj.products.count()

class ProductListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class ProductDetailtSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class RewiewsListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rewiew
        fields = '__all__'

class RewiewsDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rewiew
        fields = '__all__'
         
class ProductReviewsSerializer(serializers.ModelSerializer):

    reviews = RewiewsListSerializer(many=True, read_only=True)

    rating = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = '__all__'

    def get_rating(self, obj):
        return obj.reviews.aggregate(Avg('stars'))['stars__avg'] or 0