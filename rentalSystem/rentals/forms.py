from django import forms
from .models import Equipment, Client, Rental

class EquipmentCreationForm(forms.ModelForm):
    class Meta:
        model = Equipment
        fields = ['name', 'itemID', 'rentalPrice', 'stockQuantity']

class ClientCreationForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'email', 'phone']

class RentalCreationForm(forms.ModelForm):
    class Meta:
        model = Rental
        fields = ['client', 'equipment', 'rental_date']

        widgets = { # forces date input box
            'rental_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }

    def __init__(self, *args, **kwargs): # where kwargs helps run the initialization needed due to the fact this form needs access to the equipment & client data
        super().__init__(*args, **kwargs)

        # filters out items that are avalible (stock must be greater than 0)
        self.fields['equipment'].queryset = Equipment.objects.filter(
            stockQuantity__gt=0
        )

        self.fields['client'].queryset = Client.objects.all()