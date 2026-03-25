from django.contrib import admin

# Register your models here.
from .models import Details

class DetailsAdmin(admin.ModelAdmin):
    list_data= ['name','email','age','address','password']


admin.site.register(Details,DetailsAdmin)