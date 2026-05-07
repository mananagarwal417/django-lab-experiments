from django.shortcuts import render,redirect
from .models import Employee
from .forms import EmployeeForm

# Create your views here.
def add_employee(request):
    if request.method=='POST':
        form=EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_high_salary')
    else:
        form=EmployeeForm()
        return render(request,'add_employee.html',{'form':form})

def view_high_salary(request):
    employees=Employee.objects.filter(salary__gt=50000)
    return render(request,'high_salary.html',{'employees':employees})