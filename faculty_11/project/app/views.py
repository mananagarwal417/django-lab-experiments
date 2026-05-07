from django.shortcuts import render,redirect
from .forms import FacultyForm
from .models import Faculty

# Create your views here.
def add_faculty(request):
    if request.method=='POST':
        form=FacultyForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_faculty_list')
    else:
        form=FacultyForm()
        return render(request,'add_faculty.html',{'form':form})


def view_faculty_list(request):
    faculty_list=Faculty.objects.filter(branch__iexact='CSE', title__iexact='Professor')
    return render(request,'faculty_list.html',{'faculty_list':faculty_list})