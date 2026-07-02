from django import forms
from .models import Ticket

class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = [
            "title", "description", "requester_name", "requester_email", "category",
            "priority", "status", "assignee", "resolution_notes",
        ]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "requester_name": forms.TextInput(attrs={"class": "form-control"}),
            "requester_email": forms.EmailInput(attrs={"class": "form-control"}),
            "category": forms.Select(attrs={"class": "form-select"}),
            "priority": forms.Select(attrs={"class": "form-select"}),
            "status": forms.Select(attrs={"class": "form-select"}),
            "assignee": forms.TextInput(attrs={"class": "form-control"}),
            "resolution_notes": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }
