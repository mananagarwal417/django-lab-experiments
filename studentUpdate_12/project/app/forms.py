from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'usn', 'dept', 'grade']

class StudentUpdateForm(forms.Form):
    name = forms.CharField(max_length=100)
    grade = forms.CharField(max_length=1)