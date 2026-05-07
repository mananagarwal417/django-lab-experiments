from django.urls import path
from .views import add_student,view_o_grade_students

urlpatterns=[
    path('',add_student,name='add_student'),
    path('view_o_grade_students/',view_o_grade_students,name='view_o_grade_students'),
]