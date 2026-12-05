from django.shortcuts import render

# Create your views here.
def catalog(request):
    return render(request, 'catalog.html')

def order_create(request):
    return render(request, 'order_create.html')

def orders(request):
    return render(request, 'orders.html')

def product_detail(request):
    return render(request, 'product_detail.html')

def profile(request):
    return render(request, 'profile.html')

