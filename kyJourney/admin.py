from django.contrib import admin
from .models import LearningJourney, AboutMe

# Register models to manage them in admin
admin.site.register(LearningJourney)
admin.site.register(AboutMe)
