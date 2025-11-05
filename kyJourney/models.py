from django.db import models

# Learning Journey page model
class LearningJourney(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.title

# About Me page model
class AboutMe(models.Model):
    name = models.CharField(max_length=50)
    bio = models.TextField()
    email = models.EmailField()
    github = models.URLField(blank=True)

    def __str__(self):
        return self.name
