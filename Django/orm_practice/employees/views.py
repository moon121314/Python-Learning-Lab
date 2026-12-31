from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import Employee

def employee_info(request, employee_id):
    employee = Employee.objects.get(pk=employee_id)
    
    data = {
        "id": employee.pk,
        "name": employee.name,
        "salary": employee.salary
    }
    
    return JsonResponse(data)

def home(request):
    return HttpResponse("Welcome to Employee Management")