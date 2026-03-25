from django.shortcuts import render
from .forms import StudentForm

def index(request):
    student = StudentForm()
    fname = request.POST.get("firstname")
    lname = request.POST.get("lastname")
    email = request.POST.get("email")
    subject= request.POST.get("subject")
    bio= request.POST.get("bio")
    uniqueId= request.POST.get("uniqueId")
    gender= request.POST.get("gender")
    age = request.POST.get("age")
    country =request.POST.get("country")
    data ={
        "form":student,
        "fname": fname,
        "lname": lname,
        "email":email,
        "subject":subject,
        "bio":bio,
        "uniqueId":uniqueId,
        "gender":gender,
        "age":age,
        "country":country

    }
    return render(request, "form.html", data)