from django.contrib import admin

# Register your models here.
from .models import Employee, Student

class TestAdmin(admin.ModelAdmin):
    list_display = ("empId","empName")
class TestStudent(admin.ModelAdmin):
    list_display = ("stdId","stdName","stdPhn")


admin.site.register(Employee,TestAdmin)
admin.site.register(Student,TestStudent)