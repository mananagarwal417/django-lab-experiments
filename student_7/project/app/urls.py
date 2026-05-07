from django.urls import path
from .views import add_student,unpaid_students,delete_students

urlpatterns = [
    path('', add_student, name='add_student'),
    path('unpaid/', unpaid_students, name='unpaid_students'),
    path('delete_unpaid/', delete_students, name='delete_students'),
]