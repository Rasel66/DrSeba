from django.urls import path
from .views import *

urlpatterns = [
    path('departments/', get_department),
    path('doctors/', get_doctors),
    path('doctors-details/<int:pk>/', get_doctor_details),
    path('doctors-schedule/<int:pk>/', get_doctor_schedule),
    path('appointment/', book_appointment)
]
