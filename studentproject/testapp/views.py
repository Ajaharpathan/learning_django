from django.shortcuts import render
from testapp import models

# Create your views here.

def stdinfo(request):
    Student=models.Student.objects.all()
    return render(request,"testapp/studentinfo.html",{"Student":Student})