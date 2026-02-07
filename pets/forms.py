from django import forms
from .models import Pet


class PetForm(forms.ModelForm):
    class Meta:
        model = Pet
        fields = [
            'name',
            'pet_type',
            'color',
            'location',
            'status',
            'contact_info',
            'image'
        ]
