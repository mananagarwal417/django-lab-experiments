from django.urls import path
from .views import add_student, students_list, view_updated_students

urlpatterns=[
    path('', add_student, name='add_student'),
    path('students/', students_list, name='students_list'),
    path('updated-students/', view_updated_students, name='view_updated_students'),
]