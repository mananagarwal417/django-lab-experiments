from django.shortcuts import render
from .models import Student
# Create your views here.
def home(request):
    low_students=None
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST.get('name'),
            usn=request.POST.get('usn'),
            subject_code=request.POST.get('subject_code'),
            cie=request.POST.get('cie')
        )
        
        low_students = Student.objects.filter(cie__lt=20)
    return render(request, 'home.html', {'students': low_students})