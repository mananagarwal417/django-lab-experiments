from django.shortcuts import render,redirect
from .models import Student
from .forms import StudentForm

# Create your views here.
def add_student(request):
    if request.method=='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('students_list')
    else:
        form=StudentForm()
        return render(request,'add_student.html',{'form':form})
    
def students_list(request):
    students=Student.objects.all()
    return render(request,'student.html',{'students':students})

def view_amazon_students(request):
    amazon_students=Student.objects.filter(company__iexact='Amazon')
    return render(request,'amazon_students.html',{'amazon_students':amazon_students})