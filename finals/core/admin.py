from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'age', 'gender', 'interest', 'course']
    search_fields = ['name', 'email', 'interest', 'course']
    list_filter = ['gender', 'course']
