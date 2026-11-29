from django.shortcuts import render, redirect, get_object_or_404
from .forms import EquipmentCreationForm, ClientCreationForm, RentalCreationForm, RentalTurnInForm
from .models import Equipment, Client, Rental

# Page Requests
def home(request):
    return render(request, 'home.html')

def rental_checkout(request):
    return render(request, 'rental_checkout.html')

def rental_turnin(request):
    return render(request, 'rental_turnin.html')

def rental_management(request):
    return render(request, 'rental_management.html')

# Filter Paths
def client_information(request):
    filter_by = request.GET.get('filter', 'all')

    if filter_by == 'name':
        clients = Client.objects.all().order_by('name')

    elif filter_by == 'email':
        clients = Client.objects.all().order_by('email')

    else:
        clients = Client.objects.all()

    return render(request, 'client_information.html', {
        'clients': clients
    })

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

def rental_management(request):
    filter_type = request.GET.get('filter', 'all')

    if filter_type == 'rentalName':
        rentals = Rental.objects.select_related('equipment', 'client').order_by('equipment__name')

    elif filter_type == 'clientName':
        rentals = Rental.objects.select_related('equipment', 'client').order_by('client__name')

    elif filter_type == 'checkoutDate':
        rentals = Rental.objects.select_related('equipment', 'client').order_by('rental_date')

    elif filter_type == 'returnDate':
        rentals = Rental.objects.select_related('equipment', 'client').order_by('return_date')

    else:
        rentals = Rental.objects.select_related('equipment', 'client').all()

    return render(request, 'rental_management.html', {
        'rentals': rentals
    })


# Deletion Paths
def delete_equipment(request, equipment_id):
    if request.method == 'POST':
        equipment = get_object_or_404(Equipment, id=equipment_id)
        equipment.delete()

    return redirect('rental_inventory')

def delete_customer(request, client_email):
    if request.method == 'POST':
        client = get_object_or_404(Client, email=client_email)
        client.delete()

    return redirect('client_information')

def delete_rental(request, rental_id):
    if request.method == 'POST':
        rental = get_object_or_404(Rental, id=rental_id)
        rental.delete()

    return redirect('rental_management')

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

def update_rental_equipment(request):
    equipments = Equipment.objects.all()
    equipment = None

    if request.method == 'POST':
        equipment_id = request.POST.get('equipment_id')
        equipment = get_object_or_404(Equipment, id=equipment_id)

        form = EquipmentCreationForm(request.POST, instance=equipment)

        if form.is_valid():
            form.save()
            return redirect('rental_inventory')

    else:
        equipment_id = request.GET.get('equipment_id')

        if equipment_id:
            equipment = get_object_or_404(Equipment, id=equipment_id)
            form = EquipmentCreationForm(instance=equipment)
        else:
            form = None

    return render(request, 'update_rental_equipment.html', {
        'equipments': equipments,
        'equipment': equipment,
        'form': form
    })

def create_customer(request):
    if request.method == 'POST':
        form = ClientCreationForm(request.POST)

        if form.is_valid():
            customer = form.save()

            print("CUSTOMER SAVED:", customer)
            print("CUSTOMER ID:", customer.pk)

            return redirect('client_information')
        else:
            print("FORM ERRORS:", form.errors)

    else:
        form = ClientCreationForm()

    return render(request, 'create_customer.html', {
        'form': form
    })

def update_customer(request):
    clients = Client.objects.all()
    client = None

    if request.method == 'POST':
        original_email = request.POST.get('original_email')
        client = get_object_or_404(Client, email=original_email)

        form = ClientCreationForm(request.POST, instance=client)

        if form.is_valid():
            form.save()
            return redirect('client_information')

    else:
        client_email = request.GET.get('client_email')

        if client_email:
            client = get_object_or_404(Client, email=client_email)
            form = CustomerCreationForm(instance=client)
        else:
            form = None

    return render(request, 'update_customer.html', {
        'clients': clients,
        'client': client,
        'form': form
    })

def rental_checkout(request):
    if request.method == 'POST':
        form = RentalCreationForm(request.POST)

        if form.is_valid():
            rental = form.save(commit=False)
            equipment = rental.equipment

            if equipment.stockQuantity > 0:
                rental.save()

                equipment.stockQuantity -= 1
                equipment.save()

                return redirect('rental_management')
            else:
                form.add_error(
                    'equipment',
                    'This equipment is currently unavailable.'
                )

    else:
        form = RentalCreationForm()

    return render(request, 'rental_checkout.html', {
        'form': form
    })

def rental_turnin(request):
    if request.method == 'POST':
        form = RentalTurnInForm(request.POST)

        if form.is_valid():
            rental = form.cleaned_data['rental']
            return_date = form.cleaned_data['return_date']

            days = max((return_date - rental.rental_date).days, 1)

            total_price = rental.equipment.rentalPrice * days

            rental.return_date = return_date
            rental.save()

            equipment = rental.equipment
            equipment.stockQuantity += 1
            equipment.save()

            return render(request, 'rental_turnin.html', {
                'form': RentalTurnInForm(),
                'total_price': total_price,
                'days': days,
                'completed': True
            })

    else:
        form = RentalTurnInForm()

    return render(request, 'rental_turnin.html', {
        'form': form
    })