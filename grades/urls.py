from django.urls import path
from . import views

app_name = "grades"

urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.add, name='add'),
    path('api/students/', views.students_api, name='students_api'),
]
