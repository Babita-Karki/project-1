from django.shortcuts import render, redirect
from .forms import AttendanceForm
from .models import Attendance
from django.contrib.auth.decorators import login_required
from accounts.decorators import student_required

@student_required

@login_required
def mark_attendance(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('attendance_success')
    else:
        form = AttendanceForm()
    return render(request, 'attendance/mark_attendance.html', {'form': form})

def attendance_success(request):
    return render(request, 'attendance/success.html')

def view_attendance(request):
    records = Attendance.objects.all().order_by('date')
    return render(request, 'attendance/view_attendance.html', {'records': records})