from django.shortcuts import render
from django.http import HttpResponse


def test(request):
    try:
        return render(request, "user/test.html",{
            "name":"yasan Don"
        })
    except:
        return HttpResponse("Something went wrong!")