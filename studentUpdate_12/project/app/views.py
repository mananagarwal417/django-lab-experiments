from django.shortcuts import render,redirect
from .models import Student
from .forms import StudentForm, StudentUpdateForm

# Create your views here.
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('students_list')  
    else:
        form = StudentForm()
        return render(request, 'add_student.html', {'form': form})
    
def students_list(request):
    students=Student.objects.all()
    return render(request, 'students_list.html', {'students': students})

def view_updated_students(request):
    message=""
    if request.method=='POST':
        form=StudentUpdateForm(request.POST)
        if form.is_valid():
            name=form.cleaned_data['name']
            grade=form.cleaned_data['grade']
            updated=Student.objects.filter(name__iexact=name).update(grade=grade)
            if updated:
                message='Student grade updated successfully.'
            else:
                message='No student found with the given name.'
    else:
        form=StudentUpdateForm()
    return render(request, 'view_updated_students.html', {'form': form, 'message': message})