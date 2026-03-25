from django.http import HttpResponse
from django.shortcuts import render , redirect


def home(req):

    data = {
        "title":"Harry Potter",
        "part":"3",
        "pages":"500",
        "genres":['fictional','mystery','adventures'],
        "author":[
            {'name':"xyz",
             'age':'54',
             },
            {'name':'abc',
             "age":"64"}
        ],
        "ages":[23,23,21,12,33,14,45,14,23,3,33,34,12,2,23,20,13,30]

    }
    return render(req,'index.html',data)
