from django.shortcuts import render
from testapp.models import Employee
from django.http import HttpResponseRedirect
# Create your views here.
def empinfo(request):
    employee=Employee.objects.all()
    return render(request, 'testapp/empinfo.html', {'employee':employee})

def insert(request):
    if request.method == "POST":
       #eid=request.POST['txt1']
       eid=request.POST.get('txt1')
       en=request.POST.get('txt2')
       enm=request.POST.get('txt3')
       esl=request.POST.get('txt4')
       emp=Employee(id=eid,eno=en,ename=enm,esal=esl)
       emp.save()
    else:
        print("Get request")

    return render(request, 'testapp/insert.html')

    # emp=Employee(5,109,"Shyam",55000)
    # emp.save()
    # #return HttpResponse("<h1>insert success</h1>")

def home(request):
    return render(request,'testapp/home.html')

# def update(request,id):
#     en=108
#     enm="Anna"
#     esl=55000
#     emp=Employee(id=id,eno=en,ename=enm,esal=esl)
#     emp.save()
#     return HttpResponseRedirect('/empinfo/')
#     return render(request,'testapp/updateemp.html',{'id':id})


def update(request,id):
    if request.method=="POST":
       #eid=request.POST['txt1']
       eid=request.POST.get('txt1')
       en=request.POST.get('txt2')
       enm=request.POST.get('txt3')
       esl=request.POST.get('txt4')
       emp=Employee(id=eid,eno=en,ename=enm,esal=esl)
       emp.save()
       return HttpResponseRedirect('success')
    
    else:
        emp=Employee.objects.get(id=id)

    return render(request, 'testapp/updateemp.html', {'emp':emp})





def delete(request,id):
    emp=Employee.objects.get(id=id)
    emp.delete()
    return HttpResponseRedirect("/empinfo/")