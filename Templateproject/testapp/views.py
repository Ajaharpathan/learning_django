from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime

# Create your views here.

def courses(request):
    return render(request, "testapp/result.html")


def oopsp(request):
    return render(request,"testapp/oops.html")


def details(request):
    date=datetime.now()
    firstname="ajahar"
    city="Pune"
    d1={'date':date,'firstname':firstname,'city':city}
    return render(request,"testapp/details.html",d1)

def site(request):
    return render(request, "testapp/mywebsite.html")