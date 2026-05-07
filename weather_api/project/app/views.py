from django.shortcuts import render
import requests

API_KEY = "0c362be71c1e45a5b73f4f044d45c5e6"

# Create your views here.
def home(request):
    weather_data = None
    error=None
    
    if request.method == 'POST':
        city = request.POST.get('city')
        # Fetch weather data from OpenWeatherMap API
        url = f"http://api.openweathermap.org/data/2.5/weather"
        params = {
            'q': city,
            'appid': API_KEY,
            'units': 'metric'
        }
        response = requests.get(url, params=params)
        if response.status_code == 200:
            data = response.json()
            weather_data = {
                'city': data['name'],
                'temperature': data['main']['temp'],
                'description': data['weather'][0]['description']
            }
        else:
            error = "City not found or API error occurred."
    return render(request, 'home.html', {'weather_data': weather_data, 'error': error})