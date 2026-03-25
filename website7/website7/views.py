from django.shortcuts import render
from .forms import StudentRegistration

def index(request):
    return render(request,'index.html')

def registration(request):
    if request.method== "POST":
        fm = StudentRegistration(request.POST)
        print("from post")
        # 1 method validation  for inputs/request
        if fm.is_valid():
            print("valid form")
            # print("clean data", fm.cleaned_data['name'])
            # print("clean data", fm.cleaned_data['email'])
        #     name = fm.cleaned_data['name']
        #     email = fm.cleaned_data['email']
        #
        else:
            print("invalid form")

    else:
        fm = StudentRegistration()
        print('from get')


    return render(request,'register.html',{"form":fm})