from django.http import HttpResponse
from django.shortcuts import render
from .models import Product

# need to map the url(uniform resource locator --> (Address) /products --> then need to call index function.
def index(request):
    products = Product.objects.all()
    return render(request,'index.html',{
    'products':products
    })

def new(request):
    return HttpResponse("New Product")
