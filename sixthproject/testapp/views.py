from django.shortcuts import render
from testapp import models

# Create your views here.

def empinfo(request):
    Employee=models.Employee.objects.all()
    return render(request, "testapp/info.html",{"Employee":Employee})