from django.shortcuts import render

from .forms import EvenOddForm, MarksheetForm


def evenodd(request):
    check = EvenOddForm()
    number = request.POST.get("number")
    data = {
        "form": check,
        "number": number,
    }
    if (number):
        number = int(number)

        if (number % 2) == 0:
            result = f"{number} is a even number"
        elif (number % 2) != 0:
            result = f"{number} is a odd number"
        else:
            result = "Enter a number"
        data["result"] = str(result)
    return render(request, "evenodd.html", data)


def home(request):
    return render(request, "index.html")


def calucate(request):
    operation = request.GET.get('operation')
    firstnumber = request.GET.get('firstno')
    secondnumber = request.GET.get('secondno')
    result = int
    if (operation == "Addition"):
        result = int(firstnumber) + int(secondnumber)
    if (operation == "Subtract"):
        result = int(firstnumber) - int(secondnumber)
    if (operation == "Divide"):
        result = int(firstnumber) / int(secondnumber)
    if (operation == "Multiply"):
        result = int(firstnumber) * int(secondnumber)
    data = {
        "result": result,
        "firstnumber": firstnumber,
        "secondnumber": secondnumber
    }
    return render(request, "calculator.html", data)


def marksheet(request):
    global result
    marksheetform = MarksheetForm()
    fname = request.POST.get("firstname")
    lname = request.POST.get("lastname")
    rollno = request.POST.get("rollno")
    physics = request.POST.get("physics")
    biology = request.POST.get("biology")
    maths = request.POST.get("maths")
    chemistry = request.POST.get("chemistry")
    english = request.POST.get("english")
    informationtech = request.POST.get("informationtech")
    total_marks = 600
    data = {
        "form": marksheetform,
    }
    if(physics):
        final_marks = int(physics) + int(biology) + int(maths) + int(chemistry) + int(english) + int(informationtech)
        if (final_marks >= 500):
            result = "Distinction"
        elif (final_marks < 500 and final_marks >=400):
            result = "Second class"
        elif (final_marks < 400 and final_marks >=200):
            result = "Pass"
        elif (final_marks < 200):
            result = "Fail"
        data = {
            "form":marksheetform,
            "fname":fname,
            "lname":lname,
            "rollno":rollno,
            "physics":physics,
            "biology":biology,
            "maths":maths,
            "chemistry":chemistry,
            "english":english,
            "informationtech":informationtech,
            "total_marks":total_marks,
            "final_marks":final_marks,
            "result":str(result)
        }
    return render(request,"marksheet.html",data)


