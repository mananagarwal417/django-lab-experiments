from django.shortcuts import render,redirect
from .forms import StudentForm
from .models import Student

# Create your views here.
def add_student(request):
    if request.method=='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('unpaid_students')
    else:
        form=StudentForm()
    return render(request,'add_student.html',{'form':form})


def unpaid_students(request):
    students=Student.objects.filter(examFee=False)
    return render(request,'unpaid_students.html',{'students':students})


def delete_students(request):
    Student.objects.filter(examFee=False).delete()
    return redirect('unpaid_students')