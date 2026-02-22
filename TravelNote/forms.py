from .models import Travel
from django import forms

class TravelCreateForm(forms.ModelForm):
    class Meta:
        model = Travel
        fields = ['name_place', 'country', 'date_trip', 'description', 'photo']
        widgets = {
            'date_trip': forms.DateTimeInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
                   }