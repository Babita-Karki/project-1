from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('admin-dashboard/', views.admin_dashboard, name='admin-dashboard'),
    path('faculty-dashboard/', views.faculty_dashboard, name='faculty-dashboard'),
    path('student-dashboard/', views.student_dashboard, name='student-dashboard'),
    path('unauthorized/', views.unauthorized, name='unauthorized'),
]