from django.db import models
from django.contrib import admin

class PostAdmin(admin.ModelAdmin):
    list_display = ('text', 'data', 'temperature', 'pressure', 'humidity')

# Create your models here.
class Post(models.Model):
    text = models.TextField()
    data = models.DateTimeField()
    temperature = models.FloatField()
    pressure = models.IntegerField()
    humidity = models.IntegerField()
