from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    print(request)
    return render(request,"home.html")
def signup(request):
    #get method

    try:
        name = request.GET.get('name')
        password = request.GET.get('password')
        result = {"name":name,"password":password}

        return render(request, "signup.html", {"result":result})
    except:
        print('error')
        pass
    return render(request,"signup.html")


def signin(request):
    #post method

    try:
        result = {}
        name = request.POST.get('name')
        password = request.POST.get('password')
        result = {"name":name,"password":password}

        return render(request, "signin.html", result)
    except:
        print('error')
        pass
    return render(request,"signin.html")