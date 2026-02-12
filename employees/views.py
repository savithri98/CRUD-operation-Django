from django.contrib.auth import logout
from django.shortcuts import redirect
from rest_framework import viewsets
from .models import Employee
from .serializers import EmployeeSerializer

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

def custom_logout(request):
    logout(request)
    return redirect('admin:login')
