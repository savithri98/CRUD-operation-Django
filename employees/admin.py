from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'designation', 'salary', 'created_at')
    list_filter = ('designation', 'created_at')
    search_fields = ('first_name', 'last_name', 'email', 'designation')
    ordering = ('-created_at',)
