from django import forms
from .models import Equipment, Client, Rental

class EquipmentCreationForm(forms.ModelForm):
    class Meta:
        model = Equipment
        fields = ['name', 'itemID', 'rentalPrice', 'stockQuantity']

class CustomerCreationForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'email', 'phone']

class RentalCreationForm(forms.ModelForm):
    class Meta:
        model = Rental
        fields = ['client', 'equipment', 'rental_date', 'return_date']                             