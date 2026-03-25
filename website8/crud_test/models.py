from django.db import models

# Create your models here.
class Details(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    address = models.TextField(max_length=500)
    email = models.EmailField()
    password = models.CharField(max_length=20)
