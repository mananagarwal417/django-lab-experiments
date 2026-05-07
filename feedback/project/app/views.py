from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.
def feedback_view(request):
    return render(request, 'feedback.html')

def submit_feedback(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        feedback = request.POST.get('feedback')
        
        return JsonResponse({
            'name':name,
            'feedback':feedback
        })