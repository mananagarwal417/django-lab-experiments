from django.shortcuts import get_object_or_404, render,redirect
from .models import Employee
from .forms import EmployeeForm

# Create your views here.
def add_employee(request):
    if request.method=='POST':
        form=EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_employees')
    else:
        form=EmployeeForm()
    return render(request,'add_employee.html',{'form':form})

def list_employees(request):
    employee=Employee.objects.all()
    return render(request,'list_employees.html',{'employees':employee})

def delete_employee(request,id):
    employee=get_object_or_404(Employee,id=id)
    employee.delete()
    return redirect('list_employees')

def update_employee(request,id):
    employee=get_object_or_404(Employee,id=id)
    if(request.method=='POST'):
        form=EmployeeForm(request.POST,instance=employee)
        if form.is_valid():
            form.save()
            return redirect('list_employees')
    else:
        form=EmployeeForm(instance=employee)
    return render(request,'update_employee.html',{'form':form, 'employee':employee})