from django.http import HttpResponse

#create a view

def display(request):
    msg='hello world'
    return HttpResponse(msg)

def emp_details(request,empId):
    msg='hello world'
    return HttpResponse(empId)