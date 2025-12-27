from rest_framework import viewsets
from django.shortcuts import render
from .models import Product, Price, PriceAlert
from .serializers import ProductSerializer, PriceSerializer, PriceAlertSerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class PriceViewSet(viewsets.ModelViewSet):
    queryset = Price.objects.all()
    serializer_class = PriceSerializer


class PriceAlertViewSet(viewsets.ModelViewSet):
    queryset = PriceAlert.objects.all()
    serializer_class = PriceAlertSerializer


# صفحه وب
def home(request):
    products = Product.objects.all()
    return render(request, 'tracker/home.html', {'products': products})