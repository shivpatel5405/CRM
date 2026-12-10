from django import forms
from accounts.forms import AssignedToRoleMixin
from customers.models import Customer
from .models import Opportunity


class OpportunityForm(AssignedToRoleMixin, forms.ModelForm):
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, user=user, **kwargs)
        if user is not None and not user.is_manager():
            self.fields['customer'].queryset = Customer.objects.filter(assigned_to=user)

    class Meta:
        model = Opportunity
        fields = (
            'name', 'customer', 'amount', 'stage',
            'probability', 'expected_closing_date',
            'assigned_to', 'notes'
        )
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 500 Software Licenses Deal'}),
            'customer': forms.Select(attrs={'class': 'form-select'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'stage': forms.Select(attrs={'class': 'form-select'}),
            'probability': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'expected_closing_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'assigned_to': forms.Select(attrs={'class': 'form-select'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Deal notes or proposal terms...'}),
        }
