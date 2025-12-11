from django import forms
from .models import Faculty

class FacultyForm(forms.ModelForm):
    class Meta:
        model = Faculty
        fields = ['employee_id', 'name', 'email', 'department', 'subject', 'contact']