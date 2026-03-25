from django.db import models

# Create your models here.
from django.contrib.auth.models import User

# Create your views here.


class UserDetails(models.Model):
    user = models.OneToOneField(to=User, on_delete=models.CASCADE, primary_key=True),
    email = models.CharField(max_length=50)
    phoneNo = models.CharField(max_length=10)


