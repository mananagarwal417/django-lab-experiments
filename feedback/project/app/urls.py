from django.urls import path
from .views import feedback_view,submit_feedback

urlpatterns = [
    path('', feedback_view),   
    path('submit/', submit_feedback),
]