from django.db import models

# Create your models here.


#one to one
class User(models.Model):
    name= models.CharField(max_length=50)
    password= models.CharField(max_length=50)


    def __str__(self):
        return self.name


class UserDetails(models.Model):
    user= models.OneToOneField("User",on_delete= models.CASCADE)
    # user= models.OneToOneField("User",on_delete= models.CASCADE,limit_choices_to={'name':"abc"})
    # user= models.OneToOneField("User",on_delete= models.PROTECT)
    email= models.EmailField()
    mobile = models.TextField(max_length=12)



#one to many
# one department is associated to many employees
class Department(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Employee(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    department = models.ForeignKey(Department,on_delete=models.CASCADE)


class Student(models.Model):
    name = models.CharField(max_length=40)


    def __str__(self):
        return self.name

class Course(models.Model):
    name = models.CharField(max_length= 30)
    students = models.ManyToManyField(Student)

    def __str__(self):
        return self.name



class Stream(models.Model):
    COURSES= (("B.E.","B.E."),
              ("M.Tech","M.Tech"),
              ("PhD","PhD"))
    name = models.CharField(max_length=40)
    fees = models.FloatField()
    course= models.CharField(max_length=100, choices=COURSES)
