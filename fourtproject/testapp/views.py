from django.shortcuts import render
from testapp import models

   
# Create your views here.

def finfo(request):
    Family=models.Family.objects.all()
    return render(request,"testapp/familyinfo.html",{"Family":Family})

 