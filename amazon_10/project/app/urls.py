from django.urls import path
from .views import add_student, view_amazon_students,students_list

urlpatterns=[
    path('',add_student,name='add_student'),
    path('students/',students_list,name='students_list'),
    path('view/',view_amazon_students,name='view_amazon_students'),
]