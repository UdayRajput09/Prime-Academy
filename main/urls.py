from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path('students-life/', views.students_life_view, name='students-life'),
    path('admissions/', views.admissions_view, name='admissions'),
    path('academics/', views.academics_view, name='academics'),
    path('contact/', views.contact_view, name='contact'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
]
