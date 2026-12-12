from django.shortcuts import render
from testapp import  models # Employee

# Create your views here.
def empinfo(request):
    Employee=models.Employee.objects.all()  #same select * from  Employee
    return render(request,"testapp/empinfo.html",{"Employee":Employee})  