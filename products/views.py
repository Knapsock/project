from django.shortcuts import render
from django.http import HttpResponse

def product_list(request):
    return HttpResponse("This is the product list page")

def product_detail(request, pk):
    return HttpResponse(f"This is the product detail page for product {pk}")
