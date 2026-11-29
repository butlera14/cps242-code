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

class RentalTurnInForm(forms.Form):
    rental = forms.ModelChoiceField(
        queryset=Rental.objects.none(),
        label='Select Rental'
    )

    return_date = forms.DateField(
        label='Return Date',
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['rental'].queryset = Rental.objects.filter(
            return_date__isnull=True
        ).select_related('client', 'equipment')

        self.fields['rental'].label_from_instance = lambda rental: (
            f"{rental.client.name} - "
            f"{rental.equipment.name} - "
            f"{rental.rental_date}"
        )

    def clean(self):
        cleaned_data = super().clean()

        rental = cleaned_data.get('rental')
        return_date = cleaned_data.get('return_date')

        if rental and return_date:
            if return_date < rental.rental_date:
                self.add_error(
                    'return_date',
                    'Return date cannot be before checkout date.'
                )

        return cleaned_data