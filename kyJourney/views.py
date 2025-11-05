from django.shortcuts import render
from .models import LearningJourney, AboutMe

# Home page view
def index(request):
    journey_entries = LearningJourney.objects.all()
    return render(request, 'kyJourney/index.html', {'journey_entries': journey_entries})

# About Me page view
def about_me(request):
    about_entries = AboutMe.objects.all()
    return render(request, 'kyJourney/aboutMe.html', {'about_entries': about_entries})
