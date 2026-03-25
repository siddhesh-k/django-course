from django.shortcuts import render

def home(request):
    return render(request,'index.html')
def sports(request):
    return render(request,'sports.html')
def movies(request):
    return render(request,'movies.html')
def politics(request):
    return render(request,'politics.html')