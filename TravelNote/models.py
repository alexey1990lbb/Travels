from django.db import models
from django.contrib.auth.models import User

class Travel(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    name_place = models.CharField(max_length=200)
    country = models.CharField(max_length=100)
    date_trip = models.DateTimeField()
    description = models.TextField()
    photo = models.ImageField(upload_to='photos', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)