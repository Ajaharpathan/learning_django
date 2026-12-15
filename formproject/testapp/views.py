from django.shortcuts import render
from testapp.forms import EmpRegistration
# Create your views here.

def reg(request):
    if request.method=="POST":
        frm=EmpRegistration(request.POST)
        if frm.is_valid():
            enm=frm.cleaned_data['ename']
            eml=frm.cleaned_data['email']
            print("name:", enm)
            print("Email:", eml)
    else:
        frm=EmpRegistration()
     
    frm=EmpRegistration()
    return render(request, 'testapp/registration.html', {'forms':frm})