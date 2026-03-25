from django.shortcuts import render, redirect

# Create your views here.
from .forms import StudentForm
from .models import Student

def index(request):
    stud= StudentForm()
    if request.method =="POST":
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        obj = Student.objects.create(first_name=first_name, last_name=last_name)
        obj.save()
        return redirect('/')
    return render(request,"index.html",{'form':stud})