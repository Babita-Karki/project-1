from django.http import HttpResponse

# def home(request):
#     return HttpResponse("Students Detail Home Page")

from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm
from django.contrib.auth.decorators import login_required
from accounts.decorators import admin_required

@admin_required
@login_required
# List all students
def student_list(request):
    students = Student.objects.all()
    return render(request, 'studentsdetail/student_list.html', {'students': students})

# Add student
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'studentsdetail/add_student.html', {'form': form})

# Edit student
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'studentsdetail/edit_student.html', {'form': form})

# Delete student
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')