from django.contrib import admin

# Register your models here.
from .models import User,Stream, Student,Course, UserDetails, Department, Employee

class UserAdmin(admin.ModelAdmin):
    list_display = ["name","password"]

class UserDetailsAdmin(admin.ModelAdmin):
    list_display = ['email','mobile','user']

class DepartmentAdmin(admin.ModelAdmin):
    list_display = ["name"]

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['name','age','department']




admin.site.register(User,UserAdmin)
admin.site.register(UserDetails,UserDetailsAdmin)
admin.site.register(Department,DepartmentAdmin)
admin.site.register(Employee,EmployeeAdmin)
admin.site.register(Student)
admin.site.register(Course)
admin.site.register(Stream)