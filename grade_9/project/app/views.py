from django.shortcuts import render,redirect
from .models import Student
from .forms import StudentForm

# Create your views here.
def add_student(request):
    if request.method=='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_o_grade_students')
    else:
        form=StudentForm()
        return render(request,'add_student.html',{'form':form})
    
def view_o_grade_students(request):
    students=Student.objects.filter(grade='O')
    return render(request,'grade.html',{'students':students})