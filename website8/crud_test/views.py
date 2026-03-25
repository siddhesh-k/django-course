from django.shortcuts import render, redirect

# Create your views here.
from .forms import detailsform
from .models import Details


def index(request):
    return render(request,'index.html')

def register(request):
    return render(request,'register.html')


def create(request):
    if request.method == "POST":
        name = request.POST['name']
        age = request.POST['age']
        address = request.POST['address']
        email = request.POST['email']
        password = request.POST['password']

        obj = Details.objects.create(name= name, age= age, address=address, email=email, password= password)
        obj.save()
        return redirect('/register')

def showdata(request):
    details = Details.objects.all()
    return render(request,'showdata.html',{"details":details})

def edit(request,id):
    object= Details.objects.get(id=id)
    return render(request,'edit.html',{'object':object})

def update(request,id):
    object = Details.objects.get(id=id)
    form = detailsform(request.POST, instance=object)
    if form.is_valid:
        form.save()
        object=Details.objects.all()
        return redirect('showdata')

def delete(request,pk):
    Details.objects.filter(id=pk).delete()
    return redirect('showdata')