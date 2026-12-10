from django import forms
from accounts.forms import AssignedToRoleMixin
from customers.models import Customer
from leads.models import Lead
from opportunities.models import Opportunity
from .models import Task


class TaskForm(AssignedToRoleMixin, forms.ModelForm):
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, user=user, **kwargs)
        if user is not None and not user.is_manager():
            self.fields['customer'].queryset = Customer.objects.filter(assigned_to=user)
            self.fields['lead'].queryset = Lead.objects.filter(assigned_to=user)
            self.fields['opportunity'].queryset = Opportunity.objects.filter(assigned_to=user)

    class Meta:
        model = Task
        fields = (
            'title', 'description', 'task_type', 'priority',
            'status', 'due_date', 'assigned_to', 'customer',
            'lead', 'opportunity'
        )
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Task Title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Task description details...'}),
            'task_type': forms.Select(attrs={'class': 'form-select'}),
            'priority': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'due_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'assigned_to': forms.Select(attrs={'class': 'form-select'}),
            'customer': forms.Select(attrs={'class': 'form-select'}),
            'lead': forms.Select(attrs={'class': 'form-select'}),
            'opportunity': forms.Select(attrs={'class': 'form-select'}),
        }
