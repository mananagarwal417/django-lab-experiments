from django.shortcuts import render,redirect
from .forms import AluminiForm,FilterForm
from .models import Alumini

# Create your views here.
def add_alumini(request):
    if request.method=='POST':
        form=AluminiForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('all_alumini')
    else:
        form=AluminiForm()
    return render(request,'add_alumini.html',{'form':form})

def all_alumini(request):
    alumini_list=Alumini.objects.all()
    return render(request,'all_alumini.html',{'alumini_list':alumini_list})

def filter_alumini(request):
    alumini=None
    if request.method=='POST':
        form=FilterForm(request.POST)
        if form.is_valid():
            graduation_year=form.cleaned_data['graduation_year']
            alumini=Alumini.objects.filter(graduation_year=graduation_year)
    else:
        form=FilterForm()
    return render(request,'filter_alumini.html',{'form':form,'alumini':alumini})