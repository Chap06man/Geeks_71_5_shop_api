from product.models import *
from rest_framework.response import Response 
from rest_framework import status
from rest_framework.decorators import api_view
from product.serializer import *

@api_view(['GET'])
def api_categories_list_view(request):
    categories = Category.objects.all()
    data = CategoryListSerializer(categories, many=True).data

    return Response(status=status.HTTP_200_OK,data=data)

@api_view(['GET'])
def api_categories_detail_view(request, id):
    try:
        categories = Category.objects.get(id=id)
    except Category.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    data = CategoryDetailSerializer(categories, many=False).data

    return Response(data=data)

@api_view(['GET'])
def api_product_list_view(request):
    product = Product.objects.all()
    data = ProductListSerializer(product, many=True).data

    return Response(status=status.HTTP_200_OK,data=data)

@api_view(['GET'])
def api_product_detail_view(request, id):
    try:    
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    data = ProductDetailtSerializer(product, many=False).data
    return Response(data=data)

@api_view(['GET'])
def api_rewiews_list_view(request):
    rewiew = Rewiew.objects.all()
    data = RewiewsListSerializer(rewiew, many=True).data

    return Response(status=status.HTTP_200_OK,data=data)

@api_view(['GET'])
def api_rewiews_detail_view(request, id):
    try:    
        rewiew = Rewiew.objects.get(id=id)
    except Rewiew.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    data = RewiewsDetailSerializer(rewiew, many=False).data
    return Response(data=data)

@api_view(['GET'])
def api_product_reviews_list_view(request):

    products = Product.objects.all()
    data = ProductReviewsSerializer(products, many=True).data
    return Response(status=status.HTTP_200_OK,data=data)