from django.shortcuts import render
from .models import *
# Create your views here.
def Index(request):
    context={
        'product_fc':Product.objects.filter(category_id=9)
    }
    return render(request, 'index.html', context)

def Bcare(request):
    context={
        'product_bc':Product.objects.filter(category_id=4)
    }
    return render(request, 'bcare.html', context)

def Sets(request):
    context={
        'product_sets':Product.objects.filter(category_id=10)
    }
    return render(request, 'sets.html', context)

def Aromas(request):
    context={
        'product_aro':Product.objects.filter(category_id=5)
    }
    return render(request, 'aromas.html', context)

def Mkup(request):
    context={
        'product_mk':Product.objects.filter(category_id=8)
    }
    return render(request, 'makeup.html', context)