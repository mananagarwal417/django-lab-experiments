from django.urls import path
from .views import add_employee, list_employees, update_employee, delete_employee

urlpatterns = [
    path('', add_employee, name='add_employee'),
    path('list/', list_employees, name='list_employees'),
    path('update/<int:id>/', update_employee, name='update_employee'),
    path('delete/<int:id>/', delete_employee, name='delete_employee'),
]