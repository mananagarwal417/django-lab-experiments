from django import forms
from .models import Alumini

class AluminiForm(forms.ModelForm):
    class Meta:
        model=Alumini
        fields=['name','usn','graduation_year','company']

class FilterForm(forms.Form):
    graduation_year=forms.IntegerField(label='Enter Graduation Year')
