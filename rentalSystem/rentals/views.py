from django.shortcuts import render, redirect, get_object_or_404
from .forms import EquipmentCreationForm, ClientCreationForm, RentalCreationForm
from .models import Equipment, Client, Rental


# Page Requests
def home(request):
    return render(request, 'home.html')


def rental_checkout(request):
    return render(request, 'rental_checkout.html')


def rental_turnin(request):
    return render(request, 'rental_turnin.html')


def rental_inventory(request):
    filter_type = request.GET.get('filter', 'all')

    if filter_type == 'stockQuantity':
        equipments = Equipment.objects.all().order_by('-stockQuantity')

    elif filter_type == 'rentalPrice':
        equipments = Equipment.objects.all().order_by('rentalPrice')

    elif filter_type == 'name':
        equipments = Equipment.objects.all().order_by('name')

    else:
        equipments = Equipment.objects.all()

    return render(request, 'rental_inventory.html', {
        'equipments': equipments
    })


# Deletion Paths
def delete_equipment(request, equipment_id):
    if request.method == 'POST':
        equipment = Equipment.objects.get(id=equipment_id)
        equipment.delete()

    return redirect('rental_inventory')

# Paths with Forms
def create_rental_equipment(request):
    if request.method == 'POST':
        form = EquipmentCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('rental_inventory')
    else:
        form = EquipmentCreationForm()

    return render(request, 'create_rental_equipment.html', {
        'form': form
    })