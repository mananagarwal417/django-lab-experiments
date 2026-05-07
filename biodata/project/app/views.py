from django.shortcuts import render

# Create your views here.
def form_view(request):
    return render(request, 'form.html')

def display_view(request):
    if request.method == 'POST':
        context={
            'name': request.POST.get('name'),
            'email': request.POST.get('email')
        }
        return render(request, 'display.html', context)