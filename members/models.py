
from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.IntegerField(null=True, blank=True)
    height = models.FloatField(null=True, blank=True)
    weight = models.FloatField(null=True, blank=True)

    def __str__(self):
        return self.user.username
class Activity(models.Model):
    ACTIVITY_CHOICES = [
        ('Walking', 'Walking'),
        ('Running', 'Running'),
        ('Yoga', 'Yoga'),
        ('Gym', 'Gym'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_CHOICES)
    duration = models.IntegerField(help_text="Duration in minutes")
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.activity_type}"


class Sleep(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    hours = models.FloatField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.hours} hrs"

