from django.shortcuts import redirect
from django.contrib import messages
from functools import wraps


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, "Please login to access this page.")
            return redirect('login')

        # Allow both users with 'admin' role AND superusers
        if not (request.user.is_admin() or request.user.is_superuser):
            messages.error(request, "Access denied. Admin privileges required.")
            return redirect('unauthorized')
        return view_func(request, *args, **kwargs)

    return wrapper


def faculty_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, "Please login to access this page.")
            return redirect('login')

        # Allow faculty, admin, AND superusers
        if not (request.user.is_faculty() or request.user.is_admin() or request.user.is_superuser):
            messages.error(request, "Access denied. Faculty privileges required.")
            return redirect('unauthorized')
        return view_func(request, *args, **kwargs)

    return wrapper


def student_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, "Please login to access this page.")
            return redirect('login')

        # Allow student, admin, AND superusers
        if not (request.user.is_student() or request.user.is_admin() or request.user.is_superuser):
            messages.error(request, "Access denied. Student privileges required.")
            return redirect('unauthorized')
        return view_func(request, *args, **kwargs)

    return wrapper