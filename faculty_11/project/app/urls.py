from django.urls import path
from .views import add_faculty, view_faculty_list

urlpatterns=[
    path('',add_faculty,name='add_faculty'),
    path('faculty/',view_faculty_list,name='view_faculty_list'),
]