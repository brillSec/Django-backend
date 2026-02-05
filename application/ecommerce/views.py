from django.shortcuts import render

# Create your views here.
from .models import Product
from django.http import HttpResponse
from django.http import JsonResponse

def index(request):
    return HttpResponse("Hello, Welcome to your Ecommerce Shop")

def product_list(request):
    products = Product.objects.all().values()
    return JsonResponse(list(products), safe=False)
