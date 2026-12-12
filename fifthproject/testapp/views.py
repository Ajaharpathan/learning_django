from django.shortcuts import render
from testapp import models

# Create your views here.

def perinfor(request):
    Personal=models.Personal.objects.all()
    return render(request,"testapp/first.html",{"Personal":Personal})