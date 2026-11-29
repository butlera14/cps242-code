from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'home.html')

def rental_checkout(request):
    return render(request, 'rental_checkout.html')

def rental_turnin(request):
    return render(request, 'rental_turnin.html')

def rental_inventory(request):
    return render(request, 'rental_inventory.html')