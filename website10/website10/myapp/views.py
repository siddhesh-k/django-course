
from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request,'home.html')

def setcookie(request):
    response = HttpResponse("cookie set")
    response.set_cookie('cookie_name',"abc",max_age=120)
    # response.set_cookie('cookie_name',"abc",expires=)
    return response

def getcookie(request):
    name = request.COOKIES['cookie_name']
    # return HttpResponse("Name of the user is " + name)
    return render(request,'home.html',{'name':name})

def createsession(request):
    request.session['name']="abc"
    request.session['email'] = "abc@gmail.com"

    return HttpResponse("session is set")

def getsession(request):
    name = request.session['name']
    email = request.session['email']

    return render(request,'home.html',{"s_name":name, "s_email":email})
    # return  HttpResponse("Data collected from session: "+name+ ' ' + email)


def count(request):
    response = HttpResponse("count")
    if 'count' in request.COOKIES:
        newcount = int(request.COOKIES['count'])+1
    else:
        newcount = 1
    response =render(request, 'count.html',{"count":newcount})

    response.set_cookie('count',newcount)
    return response