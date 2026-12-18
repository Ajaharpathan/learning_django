from django.shortcuts import render, redirect
from testapp import models

# READ operation
def stdinfo(request):
    Student = models.Student.objects.all()
    return render(
        request,
        "testapp/studentinfo.html",
        {"Student": Student}
    )


# CREATE operation
def addstudent(request):
    if request.method == "POST":

        rno = request.POST.get('rno')
        name = request.POST.get('name')
        per = request.POST.get('per')

        models.Student.objects.create(
            rno=rno,
            name=name,
            per=per
        )

        return redirect('stdinfo')

    return render(request, 'testapp/addstudent.html')



def updatestudent(request, id):

    student = models.Student.objects.get(id=id)

    if request.method == "POST":

        student.rno = request.POST.get('rno')
        student.name = request.POST.get('name')
        student.per = request.POST.get('per')

        student.save()

        return redirect('stdinfo')

    return render(
        request,
        'testapp/updatestudent.html',
        {'student': student}
    )



def deletestudent(request, id):
    student = models.Student.objects.get(id=id)

    if request.method == "POST":
        student.delete()
        return redirect('stdinfo')

    return render(
        request,
        'testapp/deletestudent.html',
        {'student': student}
    )