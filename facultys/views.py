from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Faculty
from .forms import FacultyForm
from django.contrib.auth.decorators import login_required
from accounts.decorators import admin_required

@admin_required

@login_required
# List all faculty
def faculty_list(request):
    faculties = Faculty.objects.all()
    return render(request, 'facultys/faculty_list.html', {'faculties': faculties})

# Add faculty
def add_faculty(request):
    if request.method == 'POST':
        form = FacultyForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('faculty_list')
    else:
        form = FacultyForm()
    return render(request, 'facultys/add_faculty.html', {'form': form})

# Edit faculty
def edit_faculty(request, id):
    faculty = get_object_or_404(Faculty, id=id)
    if request.method == 'POST':
        form = FacultyForm(request.POST, instance=faculty)
        if form.is_valid():
            form.save()
            return redirect('faculty_list')
    else:
        form = FacultyForm(instance=faculty)
    return render(request, 'facultys/edit_faculty.html', {'form': form})

# Delete faculty
def delete_faculty(request, id):
    faculty = get_object_or_404(Faculty, id=id)
    faculty.delete()
    return redirect('faculty_list')