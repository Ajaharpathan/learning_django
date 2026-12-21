from django.shortcuts import render
from rest_framework.views import APIView
from .serializer import EmployeeSerializer
from .models import Employee
from rest_framework.response import Response
from rest_framework import status



# Create your views here.

class EmployeeList(APIView):
    def get(self, request):
        emp=Employee.objects.all()
        serializer=EmployeeSerializer(emp, many=True)
        return Response({'data':serializer.data})


    def post(self, request):
        serialize_data=EmployeeSerializer(data=request.data)
        if serialize_data.is_valid(raise_exception=True):
            obj=serialize_data.save()
            return Response({'success': '{} record inserted successfully'.format(obj.name)})
        return Response(serialize_data.errors, status=status.HTTP_400_BAD_REQUEST)


class EmployeeDetails(APIView):
    def get(self, request, id):
        emp=Employee.objects.get(id=id)
        serializer=EmployeeSerializer(emp)
        return Response({'data': serializer.data})
    def put(self, request, id):
        emp=Employee.objects.get(id=id)
        serializer=EmployeeSerializer(emp, data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response({'success':'{}.updated successfully'.format(emp.name)})

        return Response(serializer.errors, status=status.HTTP_405_METHOD_NOT_ALLOWED)

    def delete(self, request, id):
        emp=Employee.objects.get(id=id)
        emp.delete()
        return Response({'success': '{}record deleted successfully'.format(emp.name)}, status=status.HTTP_100_CONTINUE)