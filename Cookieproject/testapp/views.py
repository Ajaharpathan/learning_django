from django.shortcuts import render
import datetime

# Create your views here.

def setc(request):
    response= render(request, 'testapp/setcookies.html')
    response.set_cookie("fname", "ajahar", expires=datetime.datetime.utcnow()+datetime.timedelta(days=2))
    return response



def getc(request):
    firstname=request.COOKIES.get("fname","guest")
    return render(request, 'testapp/getcookies.html', {"firstname":firstname})


def delc(request):
    response=render(request, 'testapp/deletecookies.html')
    response.delete_cookie('fname')
    return response