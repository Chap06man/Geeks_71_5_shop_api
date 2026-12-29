"""
URL configuration for main project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from product.views import (
    api_categories_list_view,
    api_categories_detail_view,
    api_product_list_view,
    api_product_detail_view,
    api_rewiews_list_view,
    api_rewiews_detail_view,
    api_product_reviews_list_view,
)

urlpatterns = [
    path('admin/', admin.site.urls),

    #1
    path('api/v1/categories/', api_categories_list_view),
    path('api/v1/categories/<int:id>/',api_categories_detail_view),

    path('api/v1/products/', api_product_list_view),
    path('api/v1/products/<int:id>/',api_product_detail_view),

    path('api/v1/reviews/',api_rewiews_list_view),
    path('api/v1/rewiews/<int:id>/',api_rewiews_detail_view),
    #2
    path('api/v1/products/reviews/',api_product_reviews_list_view),
]
