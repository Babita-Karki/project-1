from django import forms
from .models import Attendance
from studentsdetail.models import Student
from facultys.models import Faculty

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['student', 'faculty', 'date', 'status']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }