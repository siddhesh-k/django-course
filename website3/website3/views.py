from django.shortcuts import render

def home(request):
    return render(request,'index.html')

def service(request):
    return render(request,'services.html')
def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request,'contact.html')

def master(request):
    return render(request,'using_master.html')