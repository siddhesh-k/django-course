from django.contrib import admin
from .models import UserDetails
# Register your models here.
class userDetailsAdmin(admin.ModelAdmin):
    list_display = ['email','phoneNo']

