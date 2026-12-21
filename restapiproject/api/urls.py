from django.urls import path
from testapp.views import EmployeeList
from testapp.views import EmployeeDetails
urlpatterns =[
    path('listemp/', EmployeeList.as_view()),
    path('detailemp/<id>', EmployeeDetails.as_view()),


]