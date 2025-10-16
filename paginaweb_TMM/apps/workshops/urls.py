# apps/workshops/urls.py
from django.urls import path
from . import views

app_name = 'workshops'

urlpatterns = [
    path('', views.index, name='index'),
    path('taller/<slug:slug>/', views.detail, name='detail'),
    path('inscribir/<int:pk>/', views.enroll, name='enroll'),
    path('inscripcion-exitosa/', views.success, name='success'),
]
