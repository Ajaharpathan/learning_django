from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings


# Create your views here.

def send(request):
    if request.method == "POST":
        to=request.POST.get('to')
        msg=request.POST.get("frm")
        send_mail("Testmail", msg, settings.EMAIL_HOST_USER, [to])
    return render(request, 'testapp/sendemail.html')
 
# def send(request): 
    # return render(request, 'testapp/sendemail.html')
 