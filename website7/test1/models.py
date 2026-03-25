from django.db import models

# Create your models here.
class Employee(models.Model):
    empId = models.CharField(max_length=10)
    empName = models.CharField(max_length=50)

class Student(models.Model):
    stdId = models.CharField(max_length=10)
    stdName = models.CharField(max_length=50)
    stdPhn = models.IntegerField(max_length=10)

