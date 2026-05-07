from django.urls import path
from .views import add_alumini,all_alumini,filter_alumini

urlpatterns=[
    path('',add_alumini,name='add_alumini'),
    path('view/',all_alumini,name='all_alumini'),
    path('filter/',filter_alumini,name='filter_alumini'),
]