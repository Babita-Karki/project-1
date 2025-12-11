from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .decorators import admin_required, faculty_required, student_required
from .models import User


def redirect_based_on_role(user):
    """Helper function to redirect based on user role"""
    if user.role == 'admin':
        return redirect('admin-dashboard')
    elif user.role == 'faculty':
        return redirect('faculty-dashboard')
    elif user.role == 'student':
        return redirect('student-dashboard')
    else:
        # Default fallback
        return redirect('unauthorized')


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)

            if user.role == 'admin':
                return redirect('admin-dashboard')
            elif user.role == 'faculty':
                return redirect('faculty-dashboard')
            elif user.role == 'student':
                return redirect('student-dashboard')
        else:
            messages.error(request, "Invalid username or password")
    return render(request, 'accounts/login.html')  # Already correct

def user_logout(request):
    if request.user.is_authenticated:
        messages.info(request, "You have been logged out successfully.")
    logout(request)
    return redirect('login')

def admin_dashboard(request):
    return render(request, 'accounts/dashboard/admin_dashboard.html')  # Changed

@faculty_required
def faculty_dashboard(request):
    return render(request, 'accounts/dashboard/faculty_dashboard.html')  # Changed

@student_required
def student_dashboard(request):
    return render(request, 'accounts/dashboard/student_dashboard.html')  # Changed

@login_required
def profile(request):
    return render(request, 'accounts/profile.html', {'user': request.user})


def unauthorized(request):
    return render(request, 'accounts/unauthorized.html')


@login_required
def home(request):
    """Default home page - redirects to appropriate dashboard"""
    return redirect_based_on_role(request.user)