from django.urls import path
from .views import add_employee,view_high_salary

urlpatterns=[
    path('',add_employee,name='add_employee'),
    path('high_salary/',view_high_salary,name='view_high_salary'),
]